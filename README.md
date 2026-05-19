# Sales ETL Project

## 1. Project Overview

This Sales ETL pipeline reads sales data from CSV files, applies cleaning and validation rules, converts data into Parquet format, and loads the transformed dataset into a SQL Server database.

The pipeline handles data quality by removing duplicates, cleaning null values, validating output schemas, and logging each step.

## 2. Architecture Diagram

CSV → Pandas → Parquet → SQL

1. Input: raw CSV files from `data/raw/`
2. Processing: transformation and validation with Pandas
3. Output: Parquet files written to `data/processed/`
4. Load: data inserted into SQL Server via SQLAlchemy

## 3. Technologies Used

- Python
- Pandas
- SQLAlchemy
- SQL Server

## 4. Features

- null handling
- duplicate removal
- parquet conversion
- validation
- logging

## 5. Screenshots

Include screenshots for:

- SQL tables
- VS Code editor
- pipeline log output

> Add actual screenshot images here once available.
# sales-etl-pipeline
