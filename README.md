Reddit Data Engineering Pipeline

End-to-End ETL: Reddit → Airflow → AWS S3 → AWS Glue → Athena → BigQuery

📘 Project Overview

This project demonstrates a production-style data engineering pipeline that:

1. Extracts Reddit posts using PRAW (Reddit API).

2. Processes and saves the data as CSV locally through Airflow.

3. Uploads the CSV to AWS S3 (Data Lake).

4. Transforms and validates it using AWS Glue (PySpark).

5. Query the curated dataset via AWS Athena.

6. Loads the final transformed dataset into Google BigQuery for the usage of further analytics and business intelligence dashboard.

🛠️ Stack Framework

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


📂 Project Structure
RedditDataEng/
├── dags/
│   └── reddit_dag.py
├── etls/
│   ├── reddit_etl.py
│   └── aws_etl.py
├── pipelines/
│   ├── reddit_pipeline.py
│   └── aws_s3_pipeline.py
├── glue_jobs/
│   └── reddit_glue_job.py
├── utils/
│   └── constants.py
├── config/
│   └── config.conf
├── screenshots/
│   ├── Screenshot 2025-10-08 at 04-27-44 S3 buckets S3 ap-southeast-2.png
│   ├── Screenshot 2025-10-08 at 05-05-09 Runs - Editor - AWS Glue Studio.png
│   ├── Screenshot 2025-10-08 at 05-32-07 etl_reddit_pipeline - Grid - Airflow.png
│   ├── Screenshot 2025-10-08 at 05-59-53 Query editor Athena ap-southeast-2.png
│   └── Screenshot 2025-10-08 at 06-26-01 BigQuery – My First Project – Google Cloud console.png
└── README.md

⚙️ Airflow DAG

The DAG etl_reddit_pipeline automates Reddit extraction → S3 upload.

DAG Tasks

1) reddit_extraction → fetch subreddit posts (via PRAW)

2) s3_upload → push generated CSV to S3 bucket