# ⚡ India Energy Consumption Insights Dashboard

An **interactive data analytics platform** that explores electricity consumption patterns across Indian states (2019–2020) with special focus on the **COVID-19 lockdown impact on power demand**.

This project demonstrates a complete **Data Analytics Pipeline** including ETL processing, database modeling, visualization, and an interactive web dashboard.

---

# 👨‍💻 Project Team

**Participants**

* Kartik Singh
* Ritik Raj
* Dhruv Dhawan
* Manas Kumar

---

# 📊 Project Overview

The project processes daily electricity consumption data for **33 Indian states and union territories** and provides insights through interactive visualizations and dashboards.

### Key Capabilities

* 📂 Data Cleaning and Validation
* 🗄️ Structured SQLite Database
* 📈 Analytical Visualizations (12 charts)
* 📊 Interactive Streamlit Dashboard
* 📥 Data Export for further analysis

---

# 🌐 Dashboard Preview

The dashboard allows users to explore electricity consumption patterns through:

* State-wise consumption analysis
* Region-wise comparisons
* Monthly demand trends
* Lockdown impact analysis
* Top and bottom consuming states
* Metro city electricity usage

Run locally:

```
streamlit run 04_dashboard.py
```

Open in browser:

```
http://localhost:8501
```

---

# 📁 Project Structure

```
TableauProject
│
├── 01_database_setup.py        # Database creation and loading
├── 02_data_cleaning.py         # Data validation and cleaning
├── 03_visualizations.py        # Static visualization generation
├── 04_dashboard.py             # Streamlit interactive dashboard
│
├── Consumption.csv             # Raw dataset
├── Consumption_Clean.csv       # Clean processed dataset
├── consumption.db              # SQLite database
│
├── charts/                     # Generated visualization images
│
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

---

# ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```
git clone https://github.com/yourusername/energy-consumption-dashboard.git
cd energy-consumption-dashboard
```

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

# 🔄 ETL Pipeline Execution

### Step 1 — Database Setup

```
python 01_database_setup.py
```

Creates SQLite database and loads raw data.

### Step 2 — Data Cleaning

```
python 02_data_cleaning.py
```

Performs validation checks:

* Missing values
* Duplicate records
* Data type validation

Exports cleaned dataset.

### Step 3 — Generate Visualizations

```
python 03_visualizations.py
```

Creates **12 analytical charts** saved in the `charts/` folder.

### Step 4 — Launch Dashboard

```
streamlit run 04_dashboard.py
```

---

# 📊 Key Insights

### Data Coverage

* **33 States & Union Territories**
* **16,587 Records**
* **2019 – 2020 Time Period**

### Major Findings

* Uttar Pradesh and Maharashtra show the **highest electricity demand**
* Industrial regions contribute significantly to power consumption
* COVID-19 lockdown caused a **noticeable drop in industrial electricity demand**
* Metro states show **higher consumption variability**

---

# 📈 Dashboard Features

The Streamlit dashboard provides:

✔ Dynamic KPI indicators
✔ Region and state filters
✔ Interactive charts using Plotly
✔ Real-time dataset filtering
✔ CSV download functionality

---

# 🛠 Technology Stack

| Technology | Purpose                 |
| ---------- | ----------------------- |
| Python     | Core programming        |
| Pandas     | Data manipulation       |
| SQLAlchemy | Database ORM            |
| SQLite     | Data storage            |
| Matplotlib | Static visualizations   |
| Seaborn    | Statistical plots       |
| Plotly     | Interactive charts      |
| Streamlit  | Web dashboard framework |

---

# 💡 Future Improvements

* Machine learning demand forecasting
* Electricity consumption prediction models
* Integration with real-time grid data APIs
* Weather-based electricity demand modeling

---

# 🚀 Deployment

The dashboard can be deployed easily using **Streamlit Cloud**.

Steps:

1. Push repository to GitHub
2. Go to **https://streamlit.io/cloud**
3. Connect GitHub repository
4. Select `04_dashboard.py` as the entry file

---

# 📌 Use Cases

* Energy policy analysis
* Electricity demand forecasting
* Regional infrastructure planning
* Data analytics learning project

---

# 📄 License

This project is developed for **educational and analytical purposes**.

---

# ⭐ Project Status

✔ Data Pipeline Completed
✔ Visualizations Generated
✔ Interactive Dashboard Functional
✔ Documentation Updated

---

<div align="center">

**Energy Consumption Analytics Dashboard — India**

Built using **Python • Streamlit • Plotly • Pandas**

</div>
