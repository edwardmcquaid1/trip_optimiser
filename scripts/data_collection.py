import requests
import pandas as pd
from trip_optimiser.scripts import API_KEYS

API_TOKEN = API_KEYS.API_KEY

def get_flights(origin: str, destination: str, month: str, token: str):
    """Fetches flight data from the Travelpayouts API for a given origin, destination, and month.

        Parameters:
            origin (str): The IATA code of the departure city.
            destination (str): The IATA code of the arrival city.
            month (str): The month for which to fetch flight data, in the format "YYYY-MM".
            token (str): The API token for authentication.

        Returns:
            list: A list of flight data dictionaries, or an empty list if no data is found.
    """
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
    """Converts a list of flight data dictionaries into a pandas DataFrame, selecting specific columns, parsing date columns, and sorting by a specified variable.
    
        Parameters:
            data (list): A list of flight data dictionaries.
            desired_cols (list[str]): A list of column names to include in the resulting DataFrame.
            date_cols (list[str]): A list of column names that should be parsed as dates.
            sort_var (str): The name of the column by which to sort the DataFrame.
        
        Returns:
            pd.DataFrame: A pandas DataFrame containing the selected columns, with date columns parsed and sorted by the specified variable.
    """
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