
# AutoAd Intelligence
### End-to-End Automotive Advertising Data Pipeline

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?logo=amazonwebservices&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Database-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

## Project Overview

[▶ Watch the AutoAd Intelligence Project Demo](./DEMO_1.mov)

AutoAd Intelligence is an end-to-end cloud-based data engineering project designed to automate the collection, processing and analysis of automotive advertising data.

The project focuses on BMW advertisements in the German market, using publicly available advertising data from the Meta Ads Library.

The system integrates automated data ingestion, cloud storage, data transformation, data quality validation, SQL analytics and interactive visualisation into a unified data pipeline.

## System Architecture

![AutoAd Intelligence Architecture](AutoAd%20Intelligence_%20BMW%20Data%20Pipeline.png)

## Data Pipeline Workflow

### 1. Data Extraction

- Automated extraction of BMW advertisements using Apify.
- Collection of advertisement metadata from the Meta Ads Library.
- Retrieval of structured data in JSON format.

### 2. Data Ingestion

- Automated ingestion of raw JSON datasets into Amazon S3.
- Timestamp-based file naming.
- Preservation of historical advertising records.

### 3. Data Transformation

- Data cleaning and transformation using Python and Pandas.
- Handling missing values and inconsistent records.
- Timestamp standardisation.
- Duplicate identification.
- Conversion of processed datasets into Apache Parquet format.

### 4. Data Quality and Validation

- Advertisement ID validation.
- Missing value detection.
- Timestamp and advertisement duration validation.
- Incremental batch reporting.
- Identification of new and previously collected advertisements.
- Exception handling and pipeline logging.

### 5. Cloud Storage

Amazon S3 is used to maintain separate raw and processed data layers.

- Raw layer: Original JSON datasets.
- Processed layer: Structured Parquet datasets.

AWS IAM is used for access management.

### 6. SQL Analytics

Amazon Athena enables serverless SQL queries directly against the processed datasets stored in Amazon S3.

SQL queries are used to analyse advertising trends, identify unique advertisements and retrieve the latest available record for each advertisement.

### 7. Interactive Dashboard

A Streamlit dashboard provides an interactive interface for exploring automotive advertising data.

The dashboard includes 11 key performance indicators and visualisations for understanding advertising activity, distribution and trends.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Pandas | Data transformation |
| Apify | Automated data extraction |
| Amazon S3 | Cloud data storage |
| Amazon Athena | Serverless SQL analytics |
| AWS IAM | Access management |
| Apache Parquet | Columnar data storage |
| SQL | Data querying and analysis |
| Streamlit | Dashboard development |
| Git & GitHub | Version control |

## Current Project Results

| Metric | Result |
|---|---:|
| Historical advertisement records | 140 |
| Unique advertisements | 44 |
| Dashboard KPIs | 11 |
| Missing advertisement IDs | 0 |
| Missing timestamps | 0 |
| Missing advertisement statuses | 0 |
| Invalid negative durations | 0 |

## Key Features

- Automated data extraction and ingestion.
- Cloud-based data storage.
- Structured data transformation.
- Incremental batch analysis.
- Historical data preservation.
- Data quality validation.
- Duplicate identification.
- Exception handling and logging.
- Serverless SQL analytics.
- Interactive business intelligence dashboard.

## Engineering Skills Demonstrated

- End-to-end data pipeline development.
- Cloud data architecture.
- ETL development.
- Data modelling and transformation.
- Data quality management.
- AWS cloud services integration.
- SQL-based analytical processing.
- Python automation.
- Business intelligence and data visualisation.

## Project Objective

The primary objective of AutoAd Intelligence is to demonstrate practical data engineering skills by transforming raw advertising data into structured, reliable and actionable business insights using modern cloud technologies.

## Author

**Pavan Charan Manchanapalli**

M.Sc. Data Science and Intelligent Systems  
University of Paderborn, Germany

---

Developed as an independent data engineering portfolio project.
