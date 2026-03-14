import requests
import pandas as pd
from trip_optimiser.scripts import API_KEYS

API_TOKEN = API_KEYS.API_KEY

def get_flights(origin, destination, month, token):
    url = "https://api.travelpayouts.com/aviasales/v3/prices_for_dates"

    params = {
        "origin": origin,
        "destination": destination,
        "currency": "GBP",
        "token": token
    }

    res = requests.get(url, params=params)
    data = res.json()

    return data.get("data", [])

flights = get_flights(
    origin="LON",
    destination="ROM",
    month="2026-6",
    token=API_TOKEN
)

def to_dataframe(data: pd.DataFrame, desired_cols: list[str], date_cols: list[str], sort_var: str):
    df = pd.DataFrame(data)
    df = df[desired_cols]

    for col in date_cols:
        df[col] = pd.to_datetime(df[col])
    
    df = df.sort_values(by=sort_var)
    return df


flights_df = to_dataframe(
    data=flights,
    desired_cols=["price", "departure_at", "airline"],
    date_cols=["departure_at"],
    sort_var="price"
)

print(flights_df.head())

print(pd.DataFrame(flights).columns)