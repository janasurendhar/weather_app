import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "1ddd5e84a57df4e90ecf9c4e26266556"

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning("Warning", "Please enter a city name.")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            messagebox.showerror("Error", data.get("message", "Unable to fetch weather"))
            return

        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        weather = data["weather"][0]["main"]
        description = data["weather"][0]["description"].title()
        wind_speed = data["wind"]["speed"]

        result.config(
            text=f"""
City : {city_name}, {country}

Temperature : {temperature} °C
Feels Like : {feels_like} °C

Weather : {weather}
Description : {description}

Humidity : {humidity} %
Pressure : {pressure} hPa
Wind Speed : {wind_speed} m/s
"""
        )

    except requests.exceptions.ConnectionError:
        messagebox.showerror("Error", "No Internet Connection.")

    except requests.exceptions.Timeout:
        messagebox.showerror("Error", "Request Timed Out.")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ======================
# GUI
# ======================

root = tk.Tk()
root.title("Weather Application")
root.geometry("500x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Real-Time Weather Application",
    font=("Arial", 18, "bold")
)
title.pack(pady=20)

city_label = tk.Label(root, text="Enter City Name", font=("Arial", 12))
city_label.pack()

city_entry = tk.Entry(root, width=30, font=("Arial", 14))
city_entry.pack(pady=10)

search_btn = tk.Button(
    root,
    text="Search Weather",
    font=("Arial", 12),
    command=get_weather
)
search_btn.pack(pady=10)

result = tk.Label(
    root,
    text="Weather details will appear here.",
    font=("Arial", 12),
    justify="left"
)
result.pack(pady=20)

root.mainloop()