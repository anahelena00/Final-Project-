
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

    time.sleep(1.5)  #this is a pause so I don't send too many requests to the server too quickly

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

    #The column names are not always the same for every year
    #For example, the ranking column can be called "No.", "№" or "Rank"
    #We rename them to make the column names consistent
    # Rename the three columns
    first_table.columns = ["Rank", "Song Title", "Artist(s)"]
    
    # Add a column with the year
    first_table["Year"] = year
    
    # Put the columns in the order the exercise asks for
    first_table = first_table[["Year", "Rank", "Song Title", "Artist(s)"]]

    #We add this year's table to our list
    all_years.append(first_table)


#We then combine all yearly tables into one DataFrame
#ignore_index=True creates a new index starting from 0
billboard = pd.concat(all_years, ignore_index=True)


#DATA CLEANING

#We remove rows with missing values
billboard = billboard.dropna()

# change Rank from float (1.0) to int (1)
billboard["Rank"] = billboard["Rank"].astype(int)

# remove triple """ sign:
# A program couldn't tell whether those quotes are part of the title or just the CSV wrapper.
# The rule is therefore to write each real quote twice, then wrap the whole value:
# I removed the quotation marks because they're formatting from the web page, not part of the song title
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
