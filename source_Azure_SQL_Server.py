import dlt
from dlt.sources.sql_database import sql_database
from dlt.destinations import databricks

# Fully qualified Databricks managed volume (recommended for production)
staging_volume_name = "dltHub._staging.volume"

# Databricks connector
bricks = databricks(credentials={"catalog": "dltHub"}, staging_volume_name=staging_volume_name)


user =     dlt.secrets["user.sources.credentials.user"]
password = dlt.secrets["user.sources.credentials.password"]
host =     dlt.secrets["user.sources.credentials.host"]
port =     dlt.secrets["user.sources.credentials.port"]
database = dlt.secrets["user.sources.credentials.database"]
schema =   dlt.secrets["user.sources.credentials.schema"]
driver =   dlt.secrets["user.sources.credentials.driver"]

azure_sql_alchemy_source = sql_database(
    f"mssql+pyodbc://{user}:{password}@{host}:{port}/{database}?driver={driver}&Encrypt=no&TrustServerCertificate=yes",
    backend="pyarrow",
    backend_kwargs={"tz": "UTC"},
    schema=schema
).with_resources("user")

pipeline_azure_sql = dlt.pipeline(
    pipeline_name="user",
    destination=bricks,
    dataset_name="silver"
)

load_info = pipeline_azure_sql.run(azure_sql_alchemy_source, write_disposition="replace")
print(f"LOAD INFO: \t{load_info}")
