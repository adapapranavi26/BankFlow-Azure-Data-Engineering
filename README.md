# BankFlow: Metadata-Driven Banking Data Platform on Azure

## Project Objectives

- Integrate banking data from multiple sources, including CSV, JSON, fixed-width files, and SQL Server.
- Implement incremental data ingestion for SQL Server using Azure Data Factory with timestamp-based watermark tracking.
- Store raw and processed banking data in Azure Data Lake Storage Gen2.
- Implement Bronze, Silver, and Gold layers using Azure Databricks and Delta Lake.
- Develop file-based incremental loading for CSV, JSON, and fixed-width sources using processed-file tracking.
- Apply data cleansing, validation, deduplication, and transformation using PySpark.
- Implement Slowly Changing Dimension (SCD) Type 2 to maintain customer history.
- Develop analytical datasets using Databricks SQL for banking insights.
- Create interactive banking analytics dashboards using Power BI.

## Project Architecture

BankFlow follows a Medallion Architecture to organize banking data into three layers.

### Data Sources
- CSV files
- JSON files
- Fixed-width files
- Azure SQL Database

### Data Ingestion
- CSV, JSON, and fixed-width files are ingested into Azure Data Lake Storage Gen2.
- SQL Server incremental data is extracted using Azure Data Factory with timestamp-based watermark tracking.
- File-based incremental processing uses a processed-file log to identify new or modified files.

### Data Storage and Processing
- **Bronze Layer:** Stores ingested source data.
- **Silver Layer:** Performs data cleansing, validation, deduplication, and transformation.
- **Gold Layer:** Stores business-ready analytical datasets.

### Analytics and Reporting
- Databricks SQL provides access to analytical datasets.
- Power BI connects to Databricks SQL to build interactive banking dashboards.

## Project Folder Structure

```text
BankFlow/
│
├── .vscode/
├── adf/
│
├── metadata/
│
├── notebooks/
│   ├── Bronze Ingestion/
│   ├── Silver Transformation/
│   └── Gold Transformation/
│
├── output/
│
├── powerbi/
│   └── BankFlow_Banking_Analytics_Dashboard.pbix
│
├── scripts/
│
├── source_data/
│
├── sql/
│
└── README.md
```

## Incremental Loading Strategies

BankFlow implements two approaches for incremental data processing.

### 1. File-Based Incremental Loading

Used for CSV, JSON, and fixed-width files.

- Maintains a processed-file log in Delta format.
- Tracks file path, file name, file size, and modification time.
- Identifies new or modified files.
- Processes only files that require ingestion.
- Updates the processed-file log after successful processing.

### 2. Watermark-Based Incremental Loading

Used for SQL Server data through Azure Data Factory.

- Uses a `Last_Modified_Date` column to identify changed records.
- Maintains the previous watermark in a control table.
- Extracts records modified after the previous watermark.
- Updates the watermark after successful data extraction.

These approaches help reduce unnecessary data processing and support efficient incremental ingestion.

## Medallion Architecture and Data Transformation

BankFlow uses Azure Databricks, PySpark, and Delta Lake to process banking data through three layers.

### Bronze Layer
- Stores ingested source data in Delta format.
- Maintains ingestion timestamps and source information.
- Supports incremental data ingestion.

### Silver Layer
- Performs data cleansing and standardization.
- Handles null values, duplicates, and invalid records.
- Applies data validation and transformation.
- Uses MERGE operations to insert and update records.

### Gold Layer
- Stores business-ready analytical datasets.
- Implements SCD Type 2 for customer history tracking.
- Creates customer, account, transaction, and banking summary datasets.
- Provides data for Databricks SQL and Power BI reporting.

## Power BI Dashboard

BankFlow includes an interactive banking analytics dashboard developed using Microsoft Power BI and connected to Databricks SQL.

### Dashboard Features

- Total transaction count.
- Total transaction amount.
- Successful and failed transaction analysis.
- Monthly debit and credit trends.
- City-wise transaction analysis.
- Transaction analysis by payment mode.
- Transaction status distribution.
- SQL Server customer analysis, including customer count, account type, city, and balance.

The dashboard helps users explore banking data and gain insights into customer activity and transaction patterns.

## Key Features

- Multi-source banking data integration.
- Metadata-driven fixed-width file processing.
- File-based incremental loading for CSV, JSON, and fixed-width sources.
- Watermark-based incremental loading for SQL Server using Azure Data Factory.
- Bronze, Silver, and Gold Medallion Architecture.
- Delta Lake MERGE operations for incremental data processing.
- SCD Type 2 implementation for customer history tracking.
- Data quality checks and duplicate handling.
- Databricks SQL analytical datasets.
- Interactive Power BI banking analytics dashboard.

## Skills Demonstrated

- Python programming and PySpark.
- SQL querying and data manipulation.
- Azure Data Factory pipeline development.
- Azure Data Lake Storage Gen2.
- Azure Databricks and Apache Spark.
- Delta Lake and MERGE operations.
- Incremental data loading strategies.
- Metadata-driven data processing.
- Data validation and quality checks.
- Slowly Changing Dimension (SCD) Type 2.
- Databricks SQL.
- Power BI dashboard development.

## Project Outcome

BankFlow demonstrates an end-to-end cloud-based banking data engineering solution using Microsoft Azure.

The project integrates multiple banking data sources, supports file-based and watermark-based incremental loading, processes data through Bronze, Silver, and Gold layers, and prepares analytical datasets for reporting.

It also demonstrates data transformation, data quality validation, customer history tracking using SCD Type 2, and interactive banking analytics through Power BI.