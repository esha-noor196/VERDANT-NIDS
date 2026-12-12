
# 🌿 VERDANT — Network Intrusion Detection System

## Project Overview

VERDANT is a data engineering and exploratory data
analysis project that analyzes network traffic using
the UNSW-NB15 dataset.

## Objectives

- Load network traffic data.
- Clean and preprocess datasets.
- Validate data using Pydantic.
- Store processed data in SQLite.
- Perform exploratory data analysis.
- Visualize normal and malicious traffic.
- Build an interactive Streamlit dashboard.

## Technologies Used

- Python
- Pandas
- NumPy
- Pydantic
- SQLite
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## Project Structure

```text
VERDANT_NIDS/
├── data/
├── database/
├── notebooks/
├── src/
├── dashboard/
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the data pipeline:

```bash
python main.py
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

## Dataset

UNSW-NB15 Network Traffic Dataset.

Official source:
https://research.unsw.edu.au/projects/unsw-nb15-dataset

## Project Name

VERDANT — Network Intrusion Detection System

