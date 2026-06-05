import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg2.connect(
        host = os.getenv("DB_HOST"),
        database = os.getenv("DB_NAME"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD")
    )

def get_or_create_city(cursor,city,country):
    cursor.execute("SELECT city_id FROM dim_city WHERE city = %s AND country = %s",(city,country))
    result = cursor.fetchone()
    if result:
        return result[0]
    
    cursor.execute("INSERT INTO dim_city (city,country) VALUES (%s,%s) RETURNING city_id",(city,country))
    return cursor.fetchone()[0]
def get_or_create_condition(cursor,weather):
    cursor.execute("SELECT condition_id FROM dim_condition WHERE weather = %s",(weather,))
    result = cursor.fetchone()
    if result:
        return result[0]
    cursor.execute("INSERT INTO dim_condition (weather) VALUES (%s) RETURNING condition_id",(weather,))
    return cursor.fetchone()[0]

def get_or_create_time(cursor,timestamp):
    cursor.execute("SELECT time_id FROM dim_time WHERE timestamp = %s",(timestamp,))
    result = cursor.fetchone()
    if result:
        return result[0]
    cursor.execute("""INSERT INTO dim_time (timestamp,hour,day,month,year) VALUES (%s,%s,%s,%s,%s) RETURNING time_id
                   """,
                   (timestamp,timestamp.hour,timestamp.day,timestamp.month,timestamp.year))
    return cursor.fetchone()[0]

def load_weather(data):
    print("Loading data into Star Schema....")
    conn = get_connection()
    cursor = conn.cursor()

    # dimension ids

    city_id = get_or_create_city(cursor,data["city"],data["country"])
    condition_id = get_or_create_condition(cursor,data["weather"])
    time_id = get_or_create_time(cursor,data["timestamp"])

    # facttable insertion

    cursor.execute("""
        INSERT INTO fact_weather 
        (city_id, condition_id, time_id, temperature, feels_like, humidity, pressure, wind_speed)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        city_id,
        condition_id,
        time_id,
        data["temperature"],
        data["feels_like"],
        data["humidity"],
        data["pressure"],
        data["wind_speed"]
    ))

    conn.commit()
    cursor.close()
    conn.close()
    print(f"Data loaded successfully for {data['city']}!")

                   