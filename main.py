import cv2
import time
import csv
import numpy as np
import supervision as sv
from ultralytics import YOLO
from datetime import datetime

# =====================================================
# CONFIG
# =====================================================
VIDEO_SOURCE = r"C:\Users\visha\dwell_time_local\video.mp4"
# VIDEO_SOURCE = 0  # webcam

NUM_ZONES = 2
MIN_BOX_AREA = 2000
WRITE_INTERVAL = 1.0  # seconds

# =====================================================
# MODEL
# =====================================================
model = YOLO("yolov8n.pt")

# =====================================================
# VIDEO
# =====================================================
cap = cv2.VideoCapture(VIDEO_SOURCE)
ret, first_frame = cap.read()
if not ret:
    raise RuntimeError("❌ Video not readable")

# =====================================================
# TRACKER
# =====================================================
tracker = sv.ByteTrack()

# =====================================================
# MULTI-ZONE DRAWING
# =====================================================
zones = {}
current_zone = []
zone_id = 1

def mouse_callback(event, x, y, flags, param):
    global current_zone
    if event == cv2.EVENT_LBUTTONDOWN and len(current_zone) < 4:
        current_zone.append([x, y])

cv2.namedWindow("Draw Zones")
cv2.setMouseCallback("Draw Zones", mouse_callback)

while zone_id <= NUM_ZONES:
    temp = first_frame.copy()

    for name, poly in zones.items():
        cv2.polylines(temp, [poly], True, (255, 0, 0), 2)
        cv2.putText(temp, name, tuple(poly[0]), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,0,0), 2)

    for p in current_zone:
        cv2.circle(temp, tuple(p), 5, (0, 0, 255), -1)

    cv2.putText(temp, f"Draw Zone {zone_id}", (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)

    cv2.imshow("Draw Zones", temp)

    if cv2.waitKey(1) & 0xFF == 27:
        exit()

    if len(current_zone) == 4:
        zones[f"zone_{zone_id}"] = np.array(current_zone, dtype=np.int32)
        current_zone = []
        zone_id += 1
        time.sleep(0.5)

cv2.destroyWindow("Draw Zones")

# =====================================================
# CSV
# =====================================================
csv_file = open("dwell_times.csv", "w", newline="")
csv_writer = csv.writer(csv_file)
csv_writer.writerow(["timestamp", "person_id", "zone", "dwell_seconds"])
csv_file.flush()

# =====================================================
# DWELL STATE
# =====================================================
entry_time = {}       # (id, zone) → start
last_write = {}       # (id, zone) → last write time

# =====================================================
# MAIN LOOP (GUARANTEED RUNS)
# =====================================================
while True:
    ret, frame = cap.read()
    if not ret:
        break

    now = time.time()

    results = model(frame, verbose=False)[0]
    detections = sv.Detections.from_ultralytics(results)
    detections = tracker.update_with_detections(detections)

    for zname, zpoly in zones.items():
        cv2.polylines(frame, [zpoly], True, (255,0,0), 2)
        cv2.putText(frame, zname, tuple(zpoly[0]),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,0,0), 2)

    for i in range(len(detections)):
        if detections.class_id[i] != 0 or detections.tracker_id[i] is None:
            continue

        tid = detections.tracker_id[i]
        x1, y1, x2, y2 = map(int, detections.xyxy[i])

        if (x2-x1)*(y2-y1) < MIN_BOX_AREA:
            continue

        cx, cy = (x1+x2)//2, (y1+y2)//2

        for zname, zpoly in zones.items():
            key = (tid, zname)
            inside = cv2.pointPolygonTest(zpoly, (cx, cy), False) >= 0

            if inside:
                if key not in entry_time:
                    entry_time[key] = now
                    last_write[key] = 0

                dwell = now - entry_time[key]

                if now - last_write[key] >= WRITE_INTERVAL:
                    csv_writer.writerow([
                        datetime.now(),
                        tid,
                        zname,
                        round(dwell, 2)
                    ])
                    csv_file.flush()
                    last_write[key] = now

                cv2.putText(frame, f"{zname} {dwell:.1f}s",
                            (x1, y1-5),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                            (0,255,0), 2)

        cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,0), 2)

    cv2.imshow("Dwell Time Analysis", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
csv_file.close()
cv2.destroyAllWindows()
