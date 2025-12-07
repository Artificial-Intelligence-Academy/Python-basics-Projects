import requests
from bs4 import BeautifulSoup
import re

def get_forecast_data():
    url = 'https://www.accuweather.com/en/world-weather'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    response = requests.get(url, headers=headers)
    if response.ok:
        soup = BeautifulSoup(response.content, 'html.parser')
        location_div = soup.find('div', class_='locations-list__item')
        if location_div is None:
            return None

        city_pattern = r'">([\w\s]+)<\/a><span>'
        cities = re.findall(city_pattern, str(location_div))

        temp_pattern = r'<span>(\+\d+)<span'
        temps = re.findall(temp_pattern, str(location_div))
        temps = [int(temp) for temp in temps]

        conditions_tags = location_div.find_all('span', class_='tooltip')
        conditions = [tag.get('title', '').strip() for tag in conditions_tags]

        data = list(zip(cities, temps, conditions))
        return data

    return None

forecast_data = get_forecast_data()
print(forecast_data)
