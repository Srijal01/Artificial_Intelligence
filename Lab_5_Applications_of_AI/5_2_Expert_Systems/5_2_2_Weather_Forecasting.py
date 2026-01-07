def weather_forecast(): 
    print("Simple Weather Forecast Expert System") 
    humidity = input("Is the humidity high? (yes/no): ").strip().lower() 
    cloud_cover = input("Is it cloudy? (yes/no): ").strip().lower() 
    wind = input("Is there strong wind? (yes/no): ").strip().lower() 
    temp = input("Is the temperature low? (yes/no): ").strip().lower() 
    # Rules 
    if humidity == "yes" and cloud_cover == "yes" and wind == "no": 
        forecast = "It's likely to rain." 
    elif humidity == "no" and cloud_cover == "no" and temp == "yes": 
        forecast = "It might be cold and clear." 
    elif cloud_cover == "yes" and wind == "yes": 
        forecast = "Expect cloudy and windy weather." 
    elif humidity == "no" and cloud_cover == "no" and temp == "no": 
        forecast = "It will likely be sunny and warm." 
    else: 
        forecast = "Weather is uncertain. Check with a real forecast service." 
    print("\nForecast: " + forecast) 
# Run the expert system 
weather_forecast()