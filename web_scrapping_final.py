
#First we import the libraries we need, we also put "python3 -m pip install requests beautifulsoup4 pandas lxml" in the terminal

import pandas as pd             # to be able to create the table (DataFrame) and save the CSV
import requests                 # to be able to download from the webpage
from io import StringIO         # it turns a string into an in-memory "file" that pandas can read from
import time                     # so the waiting time will work


#We then create an empty list to store the tables from each year
all_years = []


#And identify our group(who is trying to access the page) when requesting information from Wikipedia
headers = {
    "User-Agent": "Group 1, Programming exam"
}

#We loop through every year from 1980 to 2025
#We use 2025 + 1 because Python does not include the last number
for year in range(1980, 2025+1):

    #We create the Wikipedia URL for each year
    #The f-string replaces {year} with the current year
    url = f"https://en.wikipedia.org/wiki/Billboard_Year-End_Hot_100_singles_of_{year}"

    #We print the year so we can follow the progress
    print(f"Reading {year}...")

    #We request the webpage from Wikipedia
    #Timeout=30 means Python will stop waiting if the server takes too long to respond (max 30 seconds)
    response = requests.get(url, headers=headers, timeout=30)

    time.sleep(1.5)  #this is a pause so we don't send too many requests to the server too quickly

    #We check if the webpage was downloaded successfully
    #Code 200 means the request was successful. If it was unsuccesful code 400 will appear
    if response.status_code != 200:
        print(f"Could not read {year} Status code: {response.status_code}")
        continue

    #We read the HTML tables containing the word "Artist"
    #This helps us find the table with the Billboard songs
    tables = pd.read_html(StringIO(response.text), match="Artist")

    #We select the first matching table in the Wikipedia page
    first_table = tables[0]


    # We rename the three columns to what we are told in the exam paper
    first_table.columns = ["Rank", "Song Title", "Artist(s)"]
    
    # We add a column with the year
    first_table["Year"] = year
    
    # And put them in the order the exam paper asks for
    first_table = first_table[["Year", "Rank", "Song Title", "Artist(s)"]]

    #We add this year's table to our list
    all_years.append(first_table)


#We then combine all yearly tables into one DataFrame
#ignore_index=True creates a new index starting from 0
billboard = pd.concat(all_years, ignore_index=True)


#DATA CLEANING

#We remove rows with missing values
billboard = billboard.dropna()

#We change Rank from float (1.0) to int (1). This way we won't get decimals in the output
billboard["Rank"] = billboard["Rank"].astype(int)


#We also removed the quotation marks (""") around the song titles because they are part of the website's formatting and not the actual song titles. 
#Keeping them would cause Python to add extra quotation marks when writing the data to the CSV 
file
billboard["Song Title"] = billboard["Song Title"].str.replace('"','', regex=False)


#SAVING THE DATA

#We save the cleaned dataset as a CSV file on our desktop
billboard.to_csv("billboard_songs.csv", index=False)


#LASTLY, WE CHECK THE RESULTS

# We display the first five rows (five is the default setting of .head())
#This allows us to check if our data looks correct
print(billboard.head())

#We then check the total number of songs
print("Total songs:", len(billboard))
