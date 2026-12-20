import os
import requests
import datetime
#CONSTANTS
API_KEY = os.environ.get("API_KEY")
API_ID = os.environ.get("API_ID")
SHEETY_API = os.environ.get("SHEETY_API")
BASE_URL = "https://app.100daysofpython.dev"
BEARER_TOKEN = os.environ.get("BEARER_TOKEN")
now = datetime.datetime.now()
current_time = now.strftime("%H:%M:%S")
date=now.strftime("%d/%m/%Y")
#parameters
headers = {
    "Content-Type": "application/json",
    "x-app-id": API_ID,
    "x-app-key":API_KEY
}

data = {
    "query": input("Tell me which exercises you did:"),
}

response = requests.post( BASE_URL+"/v1/nutrition/natural/exercise", headers=headers, json=data)
result = response.json()
duration = result["exercises"][0]["duration_min"]
calories = result["exercises"][0]["nf_calories"]
name = result["exercises"][0]['name']
sheety_input={
    "workout":{
    "date": date,
    "time": current_time,
    "exercise": name.title(),
    "duration": duration,
    "calories": calories
    }

}
sheety_header = {"Authorization":BEARER_TOKEN}

sheety_response = requests.post( SHEETY_API,  headers = sheety_header, json=sheety_input)
