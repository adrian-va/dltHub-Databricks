import dlt
from dlt.destinations import databricks
from adlfs import AzureBlobFileSystem
import pandas as pd

# Fully qualified Databricks managed volume (recommended for production)
staging_volume_name = "dltHub._staging.volume"

# Databricks connector
bricks = databricks(credentials={"catalog": "dltHub"}, staging_volume_name=staging_volume_name)

DefaultEndpointsProtocol = dlt.secrets["review.sources.credentials.azurite_default_endpoints_protocol"]
AccountName              = dlt.secrets["review.sources.credentials.azurite_storage_account_name"]
AccountKey               = dlt.secrets["review.sources.credentials.azurite_storage_account_key"]
BlobEndpoint             = dlt.secrets["review.sources.credentials.azurite_endpoint"]

# Connect to Azurite using AzureBlobFileSystem with the provided connection string
fs = AzureBlobFileSystem(connection_string=f"DefaultEndpointsProtocol={DefaultEndpointsProtocol};AccountName={AccountName};AccountKey={AccountKey};BlobEndpoint={BlobEndpoint}")

# Define a DLT resource named "review" with overwrite behavior
@dlt.resource(name="review", write_disposition="replace")
def azurite():
    df_all = pd.DataFrame()
    for file in fs.glob('cont1/*'):
        with fs.open(file, 'rb') as f:
            df = pd.read_json(f, orient='columns')
            df_all = pd.concat([df_all, df], ignore_index=True)

    return df_all.to_dict(orient='records')


pipeline_azure_sql = dlt.pipeline(
    pipeline_name="review",
    destination=bricks,
    dataset_name="silver"
)

# Run the pipeline with the Azurite resource and overwrite existing data
load_info = pipeline_azure_sql.run(azurite(), write_disposition="replace")

print(f"LOAD INFO: \t{load_info}")
