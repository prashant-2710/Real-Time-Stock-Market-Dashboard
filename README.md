# 📈 Real-Time Stock Market Dashboard

A lightweight, interactive web application built with Python that fetches live financial data, performs moving-average analysis, and renders real-time data visualization charts. This project was developed as a core deliverable for my Python Development / Engineering Internship.

---

## 🚀 Key Features

* **Live Data Ingestion:** Connects directly to the Yahoo Finance API (`yfinance`) to fetch live-updating stock market metrics.
* **Custom Data Windows:** Allows users to pick specific historical dates and dynamically adjust the Technical Indicator (Moving Average Window) via interactive sidebars.
* **KPI Matrix Summary:** Displays real-time calculations showing the *Latest Closing Price*, *Daily Price Shifts (Delta)*, and *Total Session Volume*.
* **Interactive Visualization:** Renders high-fidelity, zoomable charts via **Plotly Express** tracking price fluctuations against technical indicator trendlines.
* **Granular Raw Data Tables:** Built-in collapsible component containing raw historical Pandas dataframes for inspection.

---

## 🛠️ Architecture & Technologies Used

* **Language:** Python 3
* **Frontend UI Framework:** Streamlit (For rapid, lightweight interface generation entirely in Python)
* **Data Processing Pipeline:** Pandas (For data filtering, array alignment, and rolling calculating metrics)
* **Visual Graphics Engine:** Plotly Express (For interactive, client-side rendered line and area graphs)
* **Data Source Layer:** yfinance (Yahoo Finance Public API)
