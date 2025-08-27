# dltHub-Databricks

This repository provides a demonstration of how to use [dltHub](https://github.com/dlt-hub/dlt) with **Databricks Free Edition** as a destination for data pipelines. It showcases how to extract data from various sources and load it into Databricks using Python scripts.

## Purpose

The project is designed to illustrate the integration of dltHub with Databricks, focusing on ingesting data from multiple external sources such as APIs, cloud storage, and databases. It serves as a practical example for users interested in building data pipelines using dltHub in a Databricks environment.

## Technologies Used

- **Python**: Primary programming language used for scripting.
- **dltHub**: Open-source library for building declarative data pipelines.
- **Databricks**: Cloud-based platform for data engineering and analytics.
- **Azure**: Used for SQL Server and Data Lake integrations.
- **Amazon S3**: Used for object storage access.

## Usage

To use this repository:

1. Clone the repository to your local environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Configure credentials and endpoints for the data sources (.dlt/config.toml and .dlt/secrets.toml)
4. Run the desired source script to extract and load data into Databricks.

## Notes

This repository is intended for educational and demonstration purposes. It assumes familiarity with Python, cloud services, and Databricks workflows.