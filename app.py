from flask import Flask, render_template, request
import  requests
import os
from dotenv import load_dotenv

app=Flask(__name__)

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL="https://api.openweathermap.org/data/2.5/weather"


@app.route("/", methods=["POST", "GET"])
def index():
    weather_data=None
    error=None

    if request.method=="POST":
        city=request.form.get("city")

        params={
            "q":city,
            "appid":API_KEY,
            "units":"metric"
        }

        response=requests.get(BASE_URL, params=params)

        if response.status_code==200:
            data = response.json()
            weather_data={
                "city":data["name"],
                "temp":data["main"]["temp"],
                "humidity":data["main"]["humidity"],
                "wind":data["wind"]["speed"]
            }
        else:
            error="City not found"

    return render_template("index.html", weather = weather_data, error=error)


if __name__=="__main__":
    app.run(debug=True)

