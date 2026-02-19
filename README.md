# 📊 Facebook Scraper & AI Analytics Report

A complete pipeline for scraping Facebook data, analyzing engagement, and generating automated AI-powered reports.

This project collects Facebook posts using Apify, processes and analyzes the data with Python, and produces visual insights and an AI-generated report summarizing performance.


## 🚀 Project Overview

The system performs three main stages:

Data Scraping

Collects Facebook posts and engagement metrics using Apify.

Data Processing & Analysis

Cleans and structures the dataset using Pandas.

Performs engagement analysis and trend detection.

Generates visualizations using Matplotlib.

AI Report Generation

Uses Gemini language models to create an automated analytical report.

Produces a PDF performance report.

Exports cleaned data to CSV.

## 🧠 Features

Facebook post scraping via Apify

Automated dataset creation

Engagement analysis (likes, comments, shares, timing)

Data visualization

AI-generated insights using Gemini

PDF report generation

CSV export for further analysis

Modular, reusable pipeline


## 🏗️ Project Structure
facebookscrapper/

│

├── AIreport.py                # Generates AI-based analytical report using Gemini

├── analysis.py                # Data analysis and visualization logic

├── app.py                     # Streamlit app / main interface

├── config.py                  # API keys and configuration

├── createdataset.py           # Dataset creation and preprocessing

├── example.env                # Environment variables template

├── facebook_performance_report.pdf   # Example generated report

├── facebookscrapper.py        # Facebook scraping via Apify

├── generatereport.py          # PDF report creation

├── main.ipynb                 # Experimentation & analysis notebook

├── requirements.txt           # Project dependencies

├── scrapped_.csv              # Example scraped dataset


## ⚙️ Tech Stack

Scraping: Apify

Language Model: Gemini

Data Processing: Pandas

Visualization: Matplotlib

App Framework: Streamlit

Reporting: Python PDF generation

Environment Management: .env configuration


## 📊 Outputs

The project generates:

scrapped_.csv → cleaned dataset

Visual analytics charts

AI-generated insights

facebook_performance_report.pdf → final report

# Examples of Analysis charts 
<img width="2000" height="600" alt="Average Type post engaged " src="https://github.com/user-attachments/assets/12a1adb0-ee7e-495f-b535-c07db732703b" />
<img width="640" height="480" alt="Distribution of Comments" src="https://github.com/user-attachments/assets/9c7c99d1-9744-42d5-8adb-b8f77b2fa07c" />
<img width="640" height="480" alt="Distribution of likes" src="https://github.com/user-attachments/assets/99908ecb-9b93-4eec-980d-e783d5ab851c" />
<img width="1200" height="600" alt="Post Performance" src="https://github.com/user-attachments/assets/d91bfeeb-3f8c-4449-bf83-4f53fec329b3" />






## 🤖 AI Reporting

Gemini is used to:

Interpret engagement metrics

Summarize trends

Highlight high-performing posts

Provide strategic recommendations

## 📥 Installation
```

git clone https://github.com/menaahmed22/Facebook-scrapper-analysis.git
cd facebookscrapper
pip install -r requirements.txt
```


## 🧪 Future Improvements

Sentiment analysis on posts

Topic modeling

Engagement prediction model

Dashboard deployment

Multi-platform social media support


## 📄 License

MIT License — free to use and modify.
