from extract import extract_weather
from transform import transform_weather
from load import load_weather

def run_pipeline(city="Karachi"):
    print("=" * 40)
    print("Starting Weather ETL Pipeline...")
    print("=" * 40)
    # step1
    raw_data = extract_weather(city)
    if not raw_data:
        print("Pipeline failed at Extract step.")
        return
    # step2 - Transform
    transformed_data = transform_weather(raw_data)
    # step 3-load
    load_weather(transformed_data)

    print("=" * 40)
    print("Pipeline completed successfully!")
    print("=" * 40)
# for single city
# if __name__ == "__main__":
#     run_pipeline("Karachi")    
# for multiple cities
if __name__ == "__main__":
    cities = ["Karachi", "Islamabad", "Lahore", "Dubai", "London"]
    
    for city in cities:
        run_pipeline(city)