# 1. IMPORTS

import pandas as pd             # to be able to create the table (DataFrame) and save the CSV
import requests                 # to be able to download from the webpage
from io import StringIO         # it turns a string into an in-memory "file" that pandas can read from
import time                     # so the waiting time will work

all_years = []
request_headers = {'User-Agent': "Group 1, Programming exam"}
#The server rejected the default Python identity, so I send a descriptive message to be identified as a project.

for year in range(1980, 2026):
    # Insert the current page number into the URL.
    url = f"https://en.wikipedia.org/wiki/Billboard_Year-End_Hot_100_singles_of_{year}" #Using an f-string we insert that number into the URL
    # Check whether the request was successful
    try:
        response = requests.get(url, headers= request_headers) #request will return a text that pandas can't read from, we will need StringIO further down
        html = (response.text) #now the html of the web is stored as a variable named html
        print("Page:", year, "Status code:", response.status_code)
    except Exception as error:
        print('Problem:', error)
    
    time.sleep(1.5)  #this is a pause so I don't send too many requests to the server too quickly

    # read_html wants a link or a file, so StringIO wraps the text so pandas can read it like a file
    tables = pd.read_html(StringIO(html), header=0, match ="Artist") #this line creates a data frame
    # I included match ="Artist" because on the page of 2012, the first table is a banner with 2 columns and 3 rows,
    # so it throws an error when I try to rename 3 columns.
    # match = "Artist" just makes read_html skip the tables without the word "Artist", so tables[0] is the song list again. 

    # Detect the first table in the wikipedia page
    first_table = tables[0]

    print(year, first_table.head())  # shows the first 5 rows
    print(year, len(first_table))  # expect 100

    # Rename the three columns
    first_table.columns = ["Rank", "Song Title", "Artist(s)"]

    # Add a column with the year
    first_table["Year"] = year

    # Put the columns in the order the exercise asks for
    first_table = first_table[["Year", "Rank", "Song Title", "Artist(s)"]]

    all_years.append(first_table)

# Join all years into one table, clean it and save it

songs_df = pd.concat(all_years, ignore_index=True) #we put all the lists in a data frame, without index for every list
songs_df = songs_df.dropna()  # remove rows with any missing value
print("The length of the ranking is: ", len(songs_df)) # to check if any songs are missing in case I accidentally deleted a row
songs_df["Rank"] = songs_df["Rank"].astype(int)  # change Rank from float (1.0) to int (1)

songs_df["Song Title"] = songs_df["Song Title"].str.replace('"','', regex=False) # remove triple """ sign
# A program couldn't tell whether those quotes are part of the title or just the CSV wrapper.
# The rule is therefore to write each real quote twice, then wrap the whole value:
# I removed the quotation marks because they're formatting from the web page, not part of the song title

print(songs_df.head())
songs_df.to_csv("billboard_songs.csv", index=False)