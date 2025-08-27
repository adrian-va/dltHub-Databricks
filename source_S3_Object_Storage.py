import dlt
from dlt.sources.filesystem import filesystem, read_csv
from dlt.destinations import databricks

# Fully qualified Databricks managed volume (recommended for production)
staging_volume_name = "dltHub._staging.volume"

# Databricks connector
bricks = databricks(credentials={"catalog": "dltHub"}, staging_volume_name=staging_volume_name)

# Initialize filesystem input
files = filesystem()
files.apply_hints(incremental=dlt.sources.incremental("modification_date"))

# Read CSV files and name source "sales"
reader = (files | read_csv()).with_name("sales")

# Set up pipeline with Databricks destination and dataset "dlt_poc"
pipeline_s3_minio = dlt.pipeline(
    pipeline_name="sales",
    destination=bricks,
    dataset_name="silver")

# Run pipeline, load data and get the results
load_info = pipeline_s3_minio.run(reader, write_disposition="append")
print(f"LOAD INFO: \n{load_info}")