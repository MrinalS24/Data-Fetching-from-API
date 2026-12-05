# fetching data from/using API
#need a library called requests
import requests
import pandas as pd
import os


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
# set is giving same number of rows as df so you know ther eis no repetition or worong codes

def download_indicator_data(indicator_name, indicator_code):
    url = (
        base_api +
        "country/all/indicator/" +
        indicator_code
    )
    parametrs = {}

