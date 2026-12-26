"""
AutoAd Intelligence - Athena Service

Executes KPI queries in AWS Athena
and returns results as Pandas DataFrames.
"""

import os
import time
import boto3
import pandas as pd

from kpi_queries import KPI_QUERIES, get_query


# ==========================================================
# AWS CONFIGURATION
# ==========================================================

AWS_REGION = "ap-south-1"
DATABASE = "autoad_intell"
CATALOG = "AwsDataCatalog"
WORKGROUP = "primary"

POLL_INTERVAL = 2
QUERY_TIMEOUT = 120

# Optional: uses workgroup settings if not provided.
OUTPUT_LOCATION = os.getenv("ATHENA_OUTPUT_LOCATION")


# ==========================================================
# ATHENA CONNECTION
# ==========================================================

athena_client = boto3.client(
    "athena",
    region_name=AWS_REGION
)


# ==========================================================
# EXECUTE SQL QUERY
# ==========================================================

def execute_query(sql):

    params = {
        "QueryString": sql,

        "QueryExecutionContext": {
            "Database": DATABASE,
            "Catalog": CATALOG
        },

        "WorkGroup": WORKGROUP
    }

    if OUTPUT_LOCATION:
        params["ResultConfiguration"] = {
            "OutputLocation": OUTPUT_LOCATION
        }

    response = athena_client.start_query_execution(
        **params
    )

    query_id = response["QueryExecutionId"]

    start_time = time.monotonic()

    while True:

        execution = athena_client.get_query_execution(
            QueryExecutionId=query_id
        )

        status = execution["QueryExecution"]["Status"]
        state = status["State"]

        if state == "SUCCEEDED":
            break

        if state in ("FAILED", "CANCELLED"):

            reason = status.get(
                "StateChangeReason",
                "Unknown error"
            )

            raise RuntimeError(
                f"Athena query {state}: {reason}\n"
                f"Query ID: {query_id}"
            )

        if time.monotonic() - start_time > QUERY_TIMEOUT:

            athena_client.stop_query_execution(
                QueryExecutionId=query_id
            )

            raise TimeoutError(
                f"Athena query timed out: {query_id}"
            )

        time.sleep(POLL_INTERVAL)

    return fetch_results(query_id)


# ==========================================================
# FETCH QUERY RESULTS
# ==========================================================

def fetch_results(query_id):

    paginator = athena_client.get_paginator(
        "get_query_results"
    )

    pages = paginator.paginate(
        QueryExecutionId=query_id
    )

    columns = []
    column_types = []
    records = []

    first_page = True

    for page in pages:

        result_set = page["ResultSet"]

        if first_page:

            metadata = result_set[
                "ResultSetMetadata"
            ]["ColumnInfo"]

            columns = [
                col["Name"]
                for col in metadata
            ]

            column_types = [
                col["Type"]
                for col in metadata
            ]

        rows = result_set.get("Rows", [])

        # Skip Athena's column header row.
        if first_page:
            rows = rows[1:]
            first_page = False

        for row in rows:

            values = [
                cell.get("VarCharValue")
                for cell in row.get("Data", [])
            ]

            values += [None] * (
                len(columns) - len(values)
            )

            records.append(values)

    df = pd.DataFrame(
        records,
        columns=columns
    )

    return convert_data_types(
        df,
        columns,
        column_types
    )


# ==========================================================
# DATA TYPE CONVERSION
# ==========================================================

def convert_data_types(df, columns, column_types):

    integer_types = {
        "tinyint",
        "smallint",
        "integer",
        "int",
        "bigint"
    }

    float_types = {
        "double",
        "float",
        "real"
    }

    for column, data_type in zip(
        columns,
        column_types
    ):

        data_type = data_type.lower()

        if data_type in integer_types:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            ).astype("Int64")

        elif (
            data_type in float_types
            or data_type.startswith("decimal")
        ):

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

        elif (
            data_type == "date"
            or data_type.startswith("timestamp")
        ):

            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

        elif data_type == "boolean":

            df[column] = df[column].map({
                "true": True,
                "false": False
            }).astype("boolean")

    return df


# ==========================================================
# EXECUTE INDIVIDUAL KPI
# ==========================================================

def fetch_kpi(kpi_name):

    sql = get_query(kpi_name)

    return execute_query(sql)


# ==========================================================
# EXECUTE ALL 11 KPIs
# ==========================================================

def fetch_all_kpis():

    results = {}

    for kpi_name in KPI_QUERIES:

        print(f"Executing: {kpi_name}")

        results[kpi_name] = fetch_kpi(
            kpi_name
        )

        print(f"Completed: {kpi_name}")

    return results


# ==========================================================
# CONNECTION AND KPI VALIDATION
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("AUTOAD INTELLIGENCE")
    print("AWS Athena KPI Validation")
    print("=" * 60)

    passed = 0
    failed = 0

    for kpi_name in KPI_QUERIES:

        try:

            print(f"\nExecuting: {kpi_name}")

            df = fetch_kpi(kpi_name)

            print(df.to_string(index=False))
            print(f"Success: {len(df)} rows")

            passed += 1

        except Exception as error:

            print(f"Failed: {kpi_name}")
            print(error)

            failed += 1

    print("\n" + "=" * 60)
    print(f"Successful queries: {passed}")
    print(f"Failed queries: {failed}")
    print("=" * 60)

    if failed:
        raise SystemExit(1)