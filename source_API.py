import dlt
from dlt.sources.filesystem import filesystem, read_csv
from dlt.destinations import databricks
from typing import Any, Optional

from dlt.sources.rest_api import (
    RESTAPIConfig,
    rest_api_resources,
)

# Fully qualified Databricks managed volume (recommended for production)
staging_volume_name = "dltHub._staging.volume"

# Databricks connector
bricks = databricks(credentials={"catalog": "dltHub"}, staging_volume_name=staging_volume_name)

api_key = dlt.secrets["status.sources.credentials.api_key"]

@dlt.source(name="web_api")
def sales_api_source() -> Any:
    config: RESTAPIConfig = {
        "client": {
            "base_url": "https://my.api.mockaroo.com",
            "auth": (
                {
                    "type": "api_key",
                    "name": "key",
                    "api_key": api_key,
                    "location": "query"
                }
            ),
        },
        "resource_defaults": {
            "primary_key": "datetime",
            "write_disposition": "merge"
        },
        "resources": [ 
            {   "name": "status.json",
                "table_name": "status"
            }],
    }

    yield from rest_api_resources(config)


# Set up pipeline with Databricks destination and dataset "dlt_poc"
pipeline_api = dlt.pipeline(
    pipeline_name="status",
    destination=bricks,
    dataset_name="silver")


# Run pipeline, load data and get the results
load_info = pipeline_api.run(sales_api_source())
print(f"LOAD INFO: \n{load_info}")