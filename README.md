# YouTube Analytics & Growth Pipeline 🚀

A professional Python-based data engineering project that automates the collection and visualization of YouTube video metrics.

## 🛠 Features
- **Automated Data Extraction:** Uses the YouTube Data API v3 to fetch real-time view counts.
- **Relational Storage:** Stores time-series data in a local SQLite3 database.
- **Data Visualization:** Utilizes Pandas and Matplotlib to generate visual growth charts.
- **Lifetime Performance Tracking:** Calculates total channel impact beyond simple daily fluctuations.

## 📊 Visual Insights
This project transforms raw API responses into visual reports, such as:
- **`lifetime_growth.png`**: Visualizes total views across the tutorial catalog.
- **`growth_chart.png`**: Highlights specific growth velocity over the tracking period.

## 💻 Tech Stack
- **Language:** Python 3.12
- **Database:** SQLite3
- **Libraries:** Pandas, Matplotlib, Google API Client

## 🚀 Setup & Usage
1. Clone the repo: `git clone https://github.com/JoelMaldonado222/yt-analytics-growth-pipeline.git`
2. Install dependencies: `pip3 install pandas matplotlib google-api-python-client`
3. Run collection: `python3 collect_data.py`
4. Generate report: `python3 analyze_data.py`