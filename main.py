import os
import requests
from dotenv import load_dotenv
from datetime import datetime,timedelta
import json
load_dotenv()
def city_input():
    city_name=input("please enter a city name: ")
    return city_name
def http_request(city):
    api_key=os.getenv("api_key_weather")
    url="https://api.weatherapi.com/v1/current.json"
    params={"key":api_key,"q":city}
    response = requests.get(url, params=params)
    return response
def create_data(response,city):
    result=response.json()
    weather_data={"city":city,"state":result["location"]["region"],"condition":result["current"]["condition"]["text"],
    "temperature":result["current"]["temp_c"],"humidity":result["current"]["humidity"],"time":str(datetime.now())}
    return weather_data
def http_request_pixa(condition):
    api_key=os.getenv("api_key_pixabay")
    url="https://pixabay.com/api/"
    params={"key":api_key,"q":condition}
    response=requests.get(url,params=params)
    return response
def load_last_weather():
    with open("weather_history.json","r") as file:
        last_weather=json.load(file)
        return last_weather
def check_last_time(city,last_weather):
    if last_weather == {}:
        return False
    the_time=datetime.now()
    return last_weather != {} and the_time - datetime.fromisoformat(last_weather["time"])<timedelta(hours=5) and city==last_weather["city"]
def save_result(current_weather):
    with open("weather_history.json","w") as file:
        json.dump(current_weather,file,indent=4)
def create_image(condition):
    image_url = condition["hits"][0]["webformatURL"]
    image_response=requests.get(image_url)
    with open("weather_image.jpg","wb") as file:
        file.write(image_response.content)
def run_program_and_outputs():
    last_weather=load_last_weather()
    city=city_input()
    if check_last_time(city,last_weather):
        print(last_weather)
    else:
        response=http_request(city)
        current_weather=create_data(response,city)
        condition=http_request_pixa(current_weather["condition"]).json()
        print(current_weather)
        create_image(condition)
        save_result(current_weather)
def main():
    run_program_and_outputs()
main()

