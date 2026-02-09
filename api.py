import requests
from tabulate import tabulate
"""lat = 9.025
lon = 38.74
"""
#url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

city=input("Enter The City ").lower().strip()
url=f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=10&language=en&format=json"
response=requests.get(url)
if response.status_code==200:
    data=response.json()
    if 'results' in data:
        city_list=[]
        for city_names in data['results']:
            selected_city={"City Name": city_names.get('name'),
                "Country": city_names.get('country', 'N/A'),
                "Latitude": city_names.get('latitude'),
                "Longitude": city_names.get('longitude'),
                "Elevation": city_names.get('elevation', 0)
                 
            }
            city_list.append(selected_city)
        print(tabulate(city_list,headers='keys',tablefmt="grid",showindex=range(1,len(city_list)+1)))
        
    else:
        print("No Data Found")   
        
        
        
        """   print(city_names['latitude'],city_names['longitude'],city_names['elevation'],city_names['country'],city_names['name'],city_names.get('country','unknown'))
    else:
           print("UNKNOWN COUNTRY!!") """
        
        
        