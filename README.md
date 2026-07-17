# 🧘 Meditation Trend Pulse

**Interactive dashboard + reproducible update workflow** analyzing global and country-level Google search interest in meditation, mindfulness, and breathwork.
Built with **Python, PyTrends, Prophet, and Streamlit** to demonstrate end-to-end data workflows: ingestion, automation, analysis, forecasting, and dashboarding.

🌐 **Live App:** [Streamlit Dashboard](https://meditationtrendpulse.streamlit.app/)  
📂 **Repo Highlights:** `/automation` · `/data` · `/notebooks` · `/streamlit`  

---

## 📖 Project Overview
How has relative search interest in meditation-related practices changed over time and across countries?
This project explores that question by combining **Google Trends data** with a reusable update pipeline, statistical forecasting, and a polished **multi-page Streamlit app**.

The project was designed as part of my portfolio to showcase skills in **data engineering, automation, analysis, and stakeholder-ready visualization**.

---

## 🛠️ Tech Stack
- **Data ingestion:** [PyTrends](https://github.com/GeneralMills/pytrends) (Google Trends unofficial API)  
- **Automation:** Python updater + configurable local cron wrapper
- **Analysis & Notebooks:** Pandas, NumPy, Matplotlib, scikit-learn metrics  
- **Forecasting:** Prophet (CmdStan backend) for time-series forecasting  
- **Dashboard:** Streamlit + Altair (custom UI components, multi-page layout)  

---

## 📂 Repository Structure
```
meditation-trend-pulse/
│
├── automation/        # update_all_datasets.py and cron-ready run_update.sh
├── data/              # 9 cleaned datasets (global, country, related queries)
├── notebooks/         # EDA + transformation notebooks for each Streamlit page
├── forecasting/       # Prophet forecasting notebook with holdout backtesting
├── streamlit/         # Streamlit app: Home + 4 pages + utils (UI components)
│   ├── pages/
│   ├── utils/
│   └── .streamlit/config.toml
├── requirements.txt   # clean dependency list
├── .gitignore
└── README.md
```

---

## 📊 Dashboard Features
- **Global Trends** → 5-year relative search interest, endpoint change, peak dates
- **Country Trends** → relative interest by country and keyword
- **Related Queries** → top & rising search queries, shared interest signals  

Each page uses custom UI components (chakra-themed cards, headers, footers) for a professional look.

---

## 🔄 Update Workflow
- The Python updater is designed to pull a rolling five-year Google Trends window and rebuild the dashboard datasets when a new weekly observation is available.
- `run_update.sh` is a local cron wrapper that requires environment-specific path and scheduler configuration.
- The published dataset snapshot currently runs through **September 28, 2025**; the repository does not imply that a scheduler is currently active.

---

## 📈 Forecasting
- Prophet models demonstrate 12-week and 52-week forecasting from the published data snapshot.
- Visuals highlight uncertainty intervals and trend direction.  
- A 26-week holdout backtest provides a basic evaluation of forecast error.

---

## ⚠️ Interpretation & Limitations
- Google Trends provides a sampled, normalized **relative-interest index (0–100)**, not raw search counts or market size.
- Scores depend on the query set, geography, and time window; country scores should not be added or interpreted as population-level demand.
- The five-year percentage table compares the first and last weekly observations, so results can be sensitive to endpoint selection and low starting values.
- Peaks, related queries, and regional patterns are descriptive associations; they do not establish why people searched or prove that an external event caused a change.
- PyTrends is an unofficial interface to Google Trends, and future reruns may return slightly different sampled values.

---

## 🎯 Why This Project Matters
This project demonstrates:  
- **End-to-end ownership** → from raw API pulls to a polished dashboard  
- **Breadth of skills** → automation, time series forecasting, dashboarding  
- **Stakeholder readiness** → insights framed for business & non-technical audiences  

---

## 👤 Author
**Saayed Alam**  
🔗 [Portfolio Website](https://saayedalam.me) | [LinkedIn](https://www.linkedin.com/in/saayedalam) | [GitHub](https://github.com/saayedalam)
