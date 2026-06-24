# ⚽ 2026 FIFA World Cup Prediction Dashboard

**by Charity David**

A live, data-driven prediction dashboard for the 2026 FIFA World Cup built with Python and Streamlit.

🔗 **Live App**: [your-app-url.streamlit.app](https://your-app-url.streamlit.app)

---

## 📌 Overview

This dashboard uses a **Bivariate Independent Poisson model** enhanced with ELO ratings, recent team form, head-to-head records, and stage-aware weighting to predict match outcomes across all 2026 World Cup fixtures.

Data is pulled live from a public dataset of 49,000+ international football results and refreshes every 5 minutes.

---

## 🧠 Prediction Model

The model combines five signals:

| Signal | Description |
|--------|-------------|
| **Poisson Distribution** | Models goals scored as independent random events |
| **ELO Ratings** | Dynamic team strength ratings updated after every match |
| **Recent Form** | Average goals scored/conceded in last 10 matches |
| **Head-to-Head** | Historical win rates between the two teams |
| **Stage Weighting** | Higher-stakes matches (finals, semis) amplify predictions |

---

## 📊 Dashboard Pages

- **Overview** — Live metrics, upcoming fixtures, recent results, ELO top 10
- **Upcoming Fixtures** — Win probabilities for all remaining matches
- **Completed Results** — Full results with expected goals vs actual
- **Deep Dive** — Simulate any fixture with win %, top scorelines, and heatmap
- **ELO Rankings** — All 48 qualified teams ranked by current ELO rating

---

## 🛠️ Tech Stack

- **Python** — Core language
- **Streamlit** — Dashboard framework
- **Pandas / NumPy** — Data processing
- **SciPy** — Poisson probability distributions
- **Matplotlib** — Custom dark-themed visualisations
- **Data source**: [github.com/martj42/international_results](https://github.com/martj42/international_results)

---

## 🚀 Run Locally

```bash
git clone https://github.com/charityd-gwamna/wc2026-dashboard.git
cd wc2026-dashboard
pip install -r requirements.txt
streamlit run app.py
```

---

## 👩🏾‍💻 Author

**Charity David** — Data Scientist  
ALX Data Science Program | Portfolio Project  
[GitHub](https://github.com/charityd-gwamna)
