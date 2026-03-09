from __future__ import annotations

from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="movie_trends_mdstack",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["movietrends", "airflow", "dbt", "quality"],
) as dag:
    create_bronze = BashOperator(
        task_id="create_bronze_table",
        bash_command="""
        set -e
        psql postgresql://warehouse:warehouse@warehouse:5432/warehouse \
          -f /opt/airflow/sql/010_bronze_tables.sql
        """,
    )

    extract = BashOperator(
        task_id="extract_tmdb_raw",
        bash_command="""
        set -e
        cd /opt/airflow
        python -m movietrends.pipelines.run_01_extract_tmdb
        """,
    )

    stage = BashOperator(
        task_id="stage_parquet",
        bash_command="""
        set -e
        cd /opt/airflow
        python -m movietrends.pipelines.run_02_stage_parquet
        """,
    )

    load_bronze = BashOperator(
        task_id="load_bronze",
        bash_command="""
        set -e
        psql postgresql://warehouse:warehouse@warehouse:5432/warehouse \
          -c "TRUNCATE TABLE bronze_movies;"
        cd /opt/airflow
        python -m movietrends.pipelines.run_03_load_bronze
        """,
    )

    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command="""
        set -e
        cd /opt/airflow/dbt/movietrends
        dbt deps
        dbt build
        """,
    )

    create_bronze >> extract >> stage >> load_bronze >> dbt_build