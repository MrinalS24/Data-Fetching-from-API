# fetching data from/using API
#need a library called requests
import requests
import pandas 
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

response = requests.get(country_url, params = country_parameters, timeout= 60) #cannot wait indefinetly, so time out if there is no response from API request

