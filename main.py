# tfl_status.py
import requests
from dotenv import load_dotenv
import os

load_dotenv()  # Load variables from .env file
TFL_API_KEY = os.getenv('TFL_API_KEY')

BASE_URL = "https://api.tfl.gov.uk/"

def get_tube_status(line_id=None):
    endpoint = "Line/Mode/tube/Status"
    params = {
        "detail": True,
        "app_key": TFL_API_KEY
    }
    if line_id:
        endpoint = f"Line/{line_id}/Status"
    
    response = requests.get(f"{BASE_URL}{endpoint}", params=params)
    response.raise_for_status()
    return response.json()

def get_planned_works(line_id=None):
    endpoint = "Line/Mode/tube/Disruption"
    params = {
        "app_key": TFL_API_KEY
    }
    if line_id:
        endpoint = f"Line/{line_id}/Disruption"
    
    response = requests.get(f"{BASE_URL}{endpoint}", params=params)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    try:
        # Test basic API connection
        print("Testing API connection...")
        # status = get_tube_status()
        # print(status)
        # print(f"Success! Retrieved status for {len(status)} tube lines")
        
        # Test planned works endpoint
        print("\nTesting planned works...")
        disruptions = get_planned_works()
        print(disruptions)
        print(f"Found {len(disruptions)} disruptions/planned works")
    except Exception as e:
        print(f"API test failed: {str(e)}")