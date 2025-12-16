# 🧠 Dwell Time Analysis with Computer Vision

<img width="1024" height="1024" alt="image" src="https://github.com/user-attachments/assets/73e9685f-9550-4a91-a36e-a55c89eb8db6" />


A real-time **multi-zone dwell time analytics system** built using **YOLOv8**, **ByteTrack**, and **OpenCV**, with results logged to **CSV (Excel-friendly)** and visualized through a **live Streamlit dashboard**.

This project simulates how retail stores, airports, malls, and public spaces measure how long people stay in specific areas.

---

## 🚀 Features

- ✅ Real-time person detection using **YOLOv8**
- ✅ Stable multi-object tracking using **ByteTrack**
- ✅ **Multi-zone dwell time analysis** (user-defined zones)
- ✅ CSV export (ready for **Excel / BI tools**)
- ✅ Live **Streamlit dashboard**
- ✅ Webcam / video / CCTV stream support
- ✅ Designed for real-world analytics use cases

---

## 🖼️ Dashboard Preview

> Live dashboard showing dwell time analytics per zone.

![Dashboard Preview](https://drive.google.com/file/d/1fJTdZTt0rC68Za6te945yKyFwIWOgRUu/view?usp=sharing)


---

## 🎥 Demo Video

> Full end-to-end demo: zone drawing → detection → dwell calculation → dashboard update.

📺 **Watch demo video:**  
[Click here to watch the demo](https://drive.google.com/file/d/1biGqzuXIueVTIbcL6X0Gbt75rJAH0c_b/view?usp=sharing)



---

## 🧠 How It Works

1. **YOLOv8** detects people in each frame  
2. **ByteTrack** assigns a stable ID to each person  
3. User defines **multiple zones** by clicking on the video  
4. System tracks how long each person stays inside each zone  
5. Dwell data is written continuously to a CSV file  
6. **Streamlit dashboard** reads the CSV and updates live  

---

## 🏗️ Project Structure

DWELL_TIME_ANALYSIS/
│
├── main.py # Computer vision + dwell logic
├── dashboard.py # Streamlit dashboard
├── dwell_times.csv # Auto-generated analytics data
├── assets/
│ ├── dashboard.png # Dashboard screenshot
│ └── demo.mp4 # Demo video
└── README.md

---

## 🛠️ Tech Stack

- **Python**
- **YOLOv8 (Ultralytics)**
- **Supervision (ByteTrack)**
- **OpenCV**
- **NumPy**
- **Pandas**
- **Streamlit**

---

## ⚙️ Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/vishal5311/DWELL_TIME_ANALYSIS.git
cd DWELL_TIME_ANALYSIS
2️⃣ Install dependencies
bash
Copy code
pip install torch ultralytics supervision opencv-python numpy pandas streamlit
▶️ How to Run
Run the dwell-time system
bash
Copy code
python main.py
Draw zones by clicking 4 points per zone

Press ESC to start analysis

Run the dashboard
bash
Copy code
streamlit run dashboard.py
Dashboard opens automatically in the browser

Updates live as data is generated

📊 Output
CSV file (dwell_times.csv)

Person ID

Zone name

Timestamp

Dwell duration (seconds)

Live Dashboard

Unique visitors

Average dwell per zone

Recent dwell events

🧪 Use Cases
🏬 Retail analytics (customer engagement)

🛫 Airport & metro monitoring

🏟️ Crowd behavior analysis

🏢 Office space optimization

🚦 Smart city & traffic analysis

🔮 Future Improvements
Heatmap visualization per zone

Alerts for high dwell time

Zone occupancy counters

Cloud deployment (AWS / GCP)

Dockerized setup

👨‍💻 Author
Vishal Kanniappan Selvaraj
Computer Vision & AI Enthusiast

🔗 GitHub: https://github.com/vishal5311

⭐ Acknowledgements
Ultralytics YOLOv8

Supervision Library

OpenCV Community

⭐ If you find this project useful, consider starring the repo!

yaml
Copy code

---

## ✅ HOW TO ADD YOUR IMAGE & VIDEO (IMPORTANT)

### 1️⃣ Create a folder:
DWELL_TIME_ANALYSIS/assets/

markdown
Copy code

### 2️⃣ Add:
- `dashboard.png` → screenshot of Streamlit dashboard  
- `demo.mp4` → screen recording of the system  

### 3️⃣ Commit & push:
```bash
git add .
git commit -m "Add README with dashboard image and demo video"
git push
