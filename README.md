# Weather ETL Pipeline
A real-world ETL pipeline that extracts live weather data 
from OpenWeatherMap API, transforms it using Python, 
and loads it into a PostgreSQL database using a Star Schema.

## Tech Stack
- Python
- PostgreSQL
- psycopg2
- OpenWeatherMap API

## Pipeline Steps
1. Extract — pulls live weather data from API
2. Transform — cleans and reshapes the data
3. Load — saves into PostgreSQL with Star Schema

## Star Schema Design
- fact_weather (main facts table)
- dim_city (city information)
- dim_condition (weather conditions)
- dim_time (time information)

