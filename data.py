# fetching data from/using API
#need a library called requests
import requests
import pandas as pd
import os
import time


#write command for python to create the respective seperate folders/file for each dataset
os.makedirs("Data/Raw_Data", exist_ok = True)

#set how many years we want the data from
data_start_year = 1990
data_end_year = 2025

base_api = "https://api.worldbank.org/v2/"

indicators = {
    "Female_LFPR" : "SL.TLF.CACT.FE.ZS",
    "Female_EDU" : "SE.SEC.ENRR.FE",
    "Fertility" : "SP.DYN.TFRT.IN",
    "GDP" : "NY.GDP.PCAP.CD"
}

#download APIs
country_url = base_api + "/country"
country_parameters = {
    "format" : "json", 
    "per_page" : 400,
}

#initiate API request
response = requests.get(country_url, params = country_parameters, timeout= 60) #cannot wait indefinetly, so time out if there is no response from API request
print(response.raise_for_status())

country_result = response.json() #giving json data
#print(country_result)

#to make sure no future response is done if the api is not goten correctly
#use expection, if eveything runs smooth then run accrodingly, do something else if something gos wrong
if len(country_result) < 2 or country_result[1] is None:
    raise Exception("No country information returned by API") #raising user built exception, program will end but more smoothly

country_records = country_result[1]
country_rows = []

for i in country_records:
    region = i["region"]["value"]
    if region == "Aggregates":
        continue # skips to the next round
    country_code = i["id"]
    if country_code == None:
        continue
    item = {"country_code" : country_code,
            "region" : region,
            "income_group" : i["incomeLevel"]["value"]}
    country_rows.append(item)


country_data_df = pd.DataFrame(country_rows)
print(country_data_df.head(10))

#make sure we only get valid country codes
#this is gonna help us to make sure we are identifing correct countries, used to get actual data for the countries
valid_cc = set(country_data_df["country_code"]) #its gonna ignore all repetitions
print(valid_cc)
print(len(valid_cc))
print(country_data_df.shape)
# set is giving same number of rows as df so you know ther eis no repetition or wrong codes


def get_api_response(url, parameters, max_attempts = 3): #instead of failing ther request, make more than one attempt
    for attempt in range(1,max_attempts +1):
        #to download API, sometimes not abel to download the data. #To manage if something goes wrong
        try:
            print("Sending API Request")
            response = requests.get(url, parameters, timeout= (60,120))
            response.raise_for_status()
            return response
        except requests.exceptions.Timeout:
            print("Request Timed Out")
        except requests.exceptions.ConnectionError:
            print("Connection Error")
        except requests.exceptions.RequestException as error:
            print(f"API Error Status: {error}")
            raise # will raise this exception to happen

        if attempt < max_attempts:
            wait_time = attempt *5
            print(f"Retrying in {wait_time} seconds")
            time.sleep(wait_time)

        else:
            print("Max Attempts Reached")
            raise


def download_indicator_data(indicator_name, indicator_code):
    url = (
        base_api +
        "country/all/indicator/" +
        indicator_code
    )
    parametrs = {
        "format" : "json",
        "per_page" : 400,
        "date" : str(data_start_year) + ":" + str(data_end_year)
    }


"""url = base_api + "country/"
parametrs = {
    "format" : "json",
    "per_page" : 400
}"""




