# 🚨 RELIEFCONNECT
### AI-Powered Emergency Response & Disaster Management Platform

**ReliefConnect** is an intelligent emergency response and disaster management platform designed to improve emergency coordination, incident prioritization, and resource allocation. It provides an interactive dashboard to monitor emergencies, identify nearby resources, and support faster decision-making during critical situations.

**Python · Streamlit · SQLite · Folium · Plotly · OpenStreetMap**

[🌐 Live Application](https://reliefconnect-smvr9kppk5i6k2vnggmghj.streamlit.app/) | [💻 GitHub Repository](https://github.com/AdityaDahima2006-beep/ReliefConnect)

---

## ⚠️ Important Notice

ReliefConnect is an academic and demonstration project designed to support emergency management workflows. Its recommendations are based on implemented rule-based prioritization and geographical distance calculations. It is not an officially certified emergency dispatch system and should not replace professional emergency services.

---

## 📌 Project at a Glance

| Category | Details |
|---|---|
| Project Name | ReliefConnect |
| Domain | AI & Disaster Management |
| Programming Language | Python |
| Frontend Framework | Streamlit |
| Database | SQLite |
| Map Integration | Folium |
| Map Provider | OpenStreetMap |
| Data Visualization | Plotly |
| Deployment | Streamlit Community Cloud |
| Interface | Premium Dark Dashboard |

### The Problem

During emergencies, managing multiple incidents, identifying critical cases, and allocating nearby resources can become challenging.

ReliefConnect aims to address these challenges through a centralized platform that organizes emergency information, prioritizes incidents, and provides geographical resource suggestions.

---

## 🚀 Key Features

### 1. Smart Emergency Prioritization
- Rule-based emergency priority calculation.
- Identifies high-priority incidents.
- Helps organize emergencies according to severity.
- Supports faster incident assessment.

### 2. Smart Emergency Routing
- Identifies geographically nearest available resources.
- Calculates straight-line geographical distances.
- Provides resource allocation suggestions.
- Helps connect incidents with suitable resources.

### 3. Interactive Emergency Map
- Integrated Folium mapping.
- OpenStreetMap integration.
- Displays incident and resource locations.
- Provides geographical visualization of emergency situations.

### 4. Emergency Management Dashboard
- Centralized emergency monitoring.
- Incident statistics.
- Resource information.
- Interactive charts and visual analytics.

### 5. Data Visualization
- Interactive Plotly graphs.
- Emergency statistics.
- Visual representation of incident information.
- Dashboard-based analytical insights.

### 6. Database Management
- SQLite database integration.
- Persistent storage of application records.
- Structured incident and resource information.

### 7. Premium User Interface
- Modern dark-themed dashboard.
- Organized application layout.
- Interactive navigation.
- User-friendly monitoring experience.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application interface |
| SQLite | Database management |
| Folium | Interactive maps |
| OpenStreetMap | Map data |
| Plotly | Interactive visualizations |
| Streamlit-Folium | Map integration |
| Git & GitHub | Version control |
| Streamlit Cloud | Application deployment |

---

## 🧠 System Architecture

```text
             RELIEFCONNECT
                   |
                   v
          Emergency Reporting
                   |
                   v
           Data Processing
                   |
          +--------+--------+
          |                 |
          v                 v
    Priority Engine    Resource Database
          |                 |
          v                 v
    Incident Ranking   Distance Calculation
          |                 |
          +--------+--------+
                   |
                   v
          Resource Suggestions
                   |
                   v
          Interactive Dashboard
                   |
          +--------+--------+
          |                 |
          v                 v
     Plotly Analytics   Folium Map
```

---

## 🔄 Application Workflow

1. Emergency incidents and resource information are managed through the application.
2. Incident information is processed by the priority calculation system.
3. The system determines incident priority using implemented rules.
4. Geographical distances between incidents and resources are calculated.
5. The application generates resource allocation suggestions.
6. Emergency information is displayed through interactive maps and dashboards.

---

## 🗺️ Mapping & Geographical Intelligence

ReliefConnect uses Folium and OpenStreetMap to visualize emergency incidents and available resources.

Its geographical functionality includes:

- Location-based incident visualization.
- Resource location mapping.
- Straight-line distance calculations.
- Nearest-resource identification.

**Technical limitation:** The current routing implementation uses geographical distance calculations, not live road-network navigation or real-time traffic information.

---

## 📊 Dashboard & Analytics

The application integrates Plotly to provide interactive graphical representations of emergency-related information.

The dashboard helps users understand:

- Emergency incident distribution.
- Priority-based incident information.
- Resource availability.
- Emergency management statistics.

---

## 💻 Installation & Setup

### Prerequisites

- Python 3.11
- Git
- VS Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/AdityaDahima2006-beep/ReliefConnect.git
```

### Step 2: Open Project Directory

```bash
cd ReliefConnect
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

If the repository includes a requirements.txt file:

```bash
pip install -r requirements.txt
```

Otherwise, install the dependencies specified by the project.

### Step 5: Run Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🌐 Live Deployment

The ReliefConnect application is deployed using Streamlit Community Cloud.

**Live Demo:**

https://reliefconnect-smvr9kppk5i6k2vnggmghj.streamlit.app/

**Source Code:**

https://github.com/AdityaDahima2006-beep/ReliefConnect

---

## 🔮 Future Enhancements

Potential improvements for future versions:

- Machine-learning-based emergency classification.
- Real-time emergency alerts and notifications.
- Live GPS-based resource tracking.
- Road-network-based navigation.
- Volunteer management system.
- Advanced emergency prediction.
- Integration with official emergency response services.

These are proposed enhancements and are not claimed as currently implemented features.

---

## 👨‍💻 Project Developer

**Aditya Kumar Dahima**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: [AdityaDahima2006-beep](https://github.com/AdityaDahima2006-beep)

LinkedIn: [Aditya Kumar Dahima](https://www.linkedin.com/in/aditya-dahima/)

---

## 📜 License

This project is intended for educational and demonstration purposes. Refer to the repository's license file for applicable usage and distribution terms.

---

### ⭐ Support

If you find ReliefConnect interesting, consider giving the repository a star on GitHub!

**Building technology for faster, smarter, and more coordinated emergency response.** 🚨   |
       
