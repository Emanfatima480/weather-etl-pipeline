from datetime import datetime
# receives raw data which s raw messy json data from the API and transforms 
# it into a clean format that we can easily work with and store in our database.
def transform_weather(raw_data):
    print("Transforming Data....")
    transformed = {
        "city":raw_data["name"],
        "country":raw_data["sys"]["country"],
        "temperature":raw_data["main"]["temp"],
        "feels_like":raw_data["main"]["feels_like"],
        "humidity":raw_data["main"]["humidity"],
        "pressure":raw_data["main"]["pressure"],
        "weather":raw_data["weather"][0]["description"],
        "wind_speed":raw_data["wind"]["speed"],
        "timestamp":datetime.now()
    }
    print(f"Transformed data for {transformed['city']} successfully!")
    return transformed
    
