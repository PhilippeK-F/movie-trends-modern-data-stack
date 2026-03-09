# Movie Trends – Modern Data Stack Pipeline

This project implements an end-to-end data pipeline that collects movie data from the TMDB API and builds analytical tables using a modern data stack.

The pipeline is orchestrated with Apache Airflow, transformations are handled with dbt, and data is stored in a PostgreSQL warehouse.

The objective is to demonstrate how a reproducible data pipeline can be built from data ingestion to analytics-ready datasets.

---

## Architecture

TMDB API  
↓  
Airflow orchestration  
↓  
Raw data (NDJSON)  
↓  
Staging transformation (Parquet)  
↓  
PostgreSQL Data Warehouse (Bronze layer)  
↓  
dbt transformations (Silver / Gold)  
↓  
Analytics tables

---

## Tech Stack

- Python
- Apache Airflow
- dbt
- PostgreSQL
- Docker
- Pandas / Parquet
- TMDB API

---

## Data Pipeline

The pipeline is composed of several steps.

### 1. Data extraction

Airflow runs a Python script that retrieves movie metadata from the TMDB API and stores it in raw format.


data/raw/tmdb_movies_YYYYMMDD.ndjson


### 2. Staging transformation

The raw dataset is cleaned and converted into a structured Parquet dataset.


data/staging/movies.parquet


### 3. Data warehouse loading

The dataset is loaded into PostgreSQL.


bronze_movies


### 4. dbt transformations

dbt models generate analytical views.


silver_movies
gold_genre_kpis
gold_year_kpis


These models also include data quality tests.

---

## Airflow DAG

The pipeline is orchestrated through an Airflow DAG:


create_bronze_table
extract_tmdb_raw
stage_parquet
load_bronze
dbt_build


Each step can be monitored directly in the Airflow interface.

---

## Quickstart

### 1. Clone the repository


git clone https://github.com/PhilippeK-F/movie-trends-modern-data-stack

cd movie-trends-modern-data-stack


### 2. Create environment variables

Create a `.env` file:


TMDB_API_KEY=your_tmdb_api_key
AIRFLOW_SECRET_KEY=your_secret_key


### 3. Start the stack


docker compose up -d --build


### 4. Open Airflow


http://localhost:8080


Login:


admin / admin


Trigger the DAG `movie_trends_mdstack`.

---

## Project structure


airflow/
dags/

src/
movietrends/
extract/
transform/
load/
pipelines/

data/
raw/
staging/

dbt/
movietrends/

sql/

docker-compose.yml


---

## Reset environment


docker compose down -v
docker compose up -d --build


---

## Author

Philippe Kirstetter-Fender
Data Engineer