# Reddit Data Engineering Pipeline 

**End-to-End ETL: Reddit → Airflow → AWS S3 → AWS Glue(Pyspark) → Athena(SQL) → BigQuery(SQL)**

---

## 📘 Project Overview
This project demonstrates a **production-grade data engineering pipeline** that automates the full **ETL (Extract, Transform, Load)** lifecycle using a combination of **Apache Airflow**, **AWS**, and **Google Cloud Platform**.

It extracts Reddit posts through the Reddit API, stages and transforms the data in AWS, and finally loads the curated dataset into BigQuery for advanced analytics and dashboarding.

---
**Reddit Data Engineering Pipeline Architecture**
![Airflow DAG Graph](images/diagram-export-09-10-2025-7_39_34-am.png)

## Project Description
This pipeline simulates a **real-world data integration scenario done by companies**, designed to:

- Extract top posts from Reddit using **PRAW (Python Reddit API Wrapper)**.  
- Store the raw data in an **Amazon S3 Data Lake**.  
- Perform scalable transformations and data quality checks using **AWS Glue(PySpark)**.  
- Validate and query the processed data via **Amazon Athena**.  
- Load the final curated dataset into **Google BigQuery** for business intelligence or visualization tools.

The goal is to showcase how a  **data engineer** can build a resilient and scalable ETL pipeline combining automation (Airflow), data lakes (S3), transformation engines (Glue), and data warehouses (BigQuery).

---

##⚙️End-to-End Data Flow Summary

1) Airflow DAG triggers Reddit data extraction.      
![Airflow DAG](images/Screenshot 2025-10-08 at 05-32-07 etl_reddit_pipeline - Grid - Airflow.png)
2) Data is transformed with pandas and stored as CSV/Parquet.

3) Files are uploaded to Amazon S3 (raw).

4) AWS Glue performs further ETL and stores to S3 (transformed dataset).

5) Storage Transfer Service syncs the transformed files from S3 to Google Cloud Storage.

6) BigQuery loads data from GCS into staging tables.

7) SQL transformations refine it into production-curated tables for analytics.


## How to Run This Project
🧩 Prerequisites

Ensure you have:

Python 3.9+

Docker + Docker Compose (for Airflow)

AWS account with S3 & Glue access

Google Cloud project with BigQuery enabled

Reddit API credentials (client_id, client_secret, user_agent)

⚙️Setup Environment
# Clone this repository
git clone https://github.com/<your-username>/RedditDataEng.git
cd RedditDataEng

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

docker-compose build
docker-compose up -d

$
---



## 🛠️ Stack Framework

| Layer                | Tool                      | Function                     |
| -------------------- | ------------------------- | ---------------------------- |
| **Orchestration**    | Apache Airflow            | Manages ETL execution        |
| **API Extraction**   | PRAW                      | Connects to Reddit API       |
| **Data Processing**  | Pandas / NumPy            | Local transformations        |
| **Data Lake**        | Amazon S3                 | Stores raw & curated CSVs    |
| **ETL Engine**       | AWS Glue (PySpark)        | Distributed transformations  |
| **Data Validation**  | AWS Glue DQ               | Column & record-level checks |
| **Query Engine**     | Amazon Athena             | Ad-hoc SQL over S3           |
| **Warehouse**        | Google BigQuery           | Final analytics storage      |

---

## 📂 Project Structure

```text
RedditDataEng/
├── dags/                        # Airflow DAG definition
│   └── reddit_dag.py
├── etls/                        # Extract + Load scripts
│   ├── reddit_etl.py
│   └── aws_etl.py
├── pipelines/                   # Pipeline orchestration logic
│   ├── reddit_pipeline.py
│   └── aws_s3_pipeline.py
├── glue_jobs/                   # AWS Glue PySpark transformation job
│   └── reddit_glue_job.py
├── utils/                       # Configuration loader and constants
│   └── constants.py
├── config/                      # Credentials and paths
│   └── config.conf
├── screenshots/                 # Documentation screenshots
│   ├── S3 buckets (ap-southeast-2).png
│   ├── AWS Glue job run.png
│   ├── Airflow DAG graph.png
│   ├── Athena query.png
│   └── BigQuery schema.png
└── README.md                    # Project documentation
