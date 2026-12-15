import pandas as pd             # to be able to create the table (DataFrame) and save the CSV
import requests                 # to be able to download from the webpage
from io import StringIO         # it turns a string into an in-memory "file" that pandas can read from
import time                     # so the waiting time will work
import plotly.express as px         # to be able to create the visualizations
from dash import Dash, dcc, html  # to be able to create the dashboard

""" Develop an interactive dashboard using Plotly and Dash with filters for:
 ● Year range (1980 - 2025)
 ● Artist
 ● Rank range (1 - 100)
 All visualizations should update when users change these filters"""
 
 ## The dashboard should react to live changes -> interactive
 
''' In computer information systems, a dashboard is a type of graphical user interface 
 which often provides at-a-glance views of data relevant to a particular objective or 
 process through a combination of visualizations and summary information 
 https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(20)30120-1/fulltext'''
 
 ## This means that the graphics we include are up to choice to what we think is relevant
 
df= pd.read_csv("billboard_songs.csv")

#totals = df.groupby('Year', as_index=False).sum()

#I want to define a year range filter for a pie chart

age_range_year_list = ["80s", "90s", "00s", "10s", "20s"]
entries_year_list = [0] * len(age_range_year_list)
min_year = df['Year'].min()
max_year = df['Year'].max() 
#print(entries_year_list)
#print(min_year, max_year)
for item in range (len(df)):
    #find the yeat of the item: 
    # https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.loc.html
    year = df.loc[item, "Year"]
    artist = df.loc[item, "Artist(s)"]
    #Find an age range for each entry. With this formula the number will correspond to the index of year_range_year_list
    age_range = int( (year- min_year) / 10 ) # could have also used floor division
    entries_year_list[age_range] += 1 # adds an occurrence to the age bracket
    #print(age_range, entries_year_list)
    #print(artist)
    #pass
    
    ## Can add more features here!

#Goes to the feature and counts the occurences and returns the top 10: 
# https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.count.html
#https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.head.html
#https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html
top_artists_list = df['Artist(s)'].value_counts().head(10).sort_values(ascending=True)
#print(top_artists_list)


year_occurrences = dict(zip(age_range_year_list, entries_year_list)) #lecture 9
#print(year_occurrences) #correspond age range to dictionary!!

#https://plotly.com/python/figure-labels/
horizontal_bar_fig = px.bar(top_artists_list, orientation='h', labels={"value": "# of Songs", "Artist(s)": "Artist"}, title="Top 10 Artists")
#horizontal_bar_fig.write_html("songs_per_decade.html") 
#horizontal_bar_fig.show() #show the horizontal bar chart in a browser window

#https://www.geeksforgeeks.org/python/python-dictionary-values/
pie_fig = px.pie(values=year_occurrences.values(), names=year_occurrences.keys(), title="Number of songs per decade")
#pie_fig.write_html("songs_per_decade.html") #save the pie chart as an html file
#pie_fig.show() #show the pie chart in a browser window

''' Make the graphs pretty'''
# Source - https://stackoverflow.com/a/62648641
# Posted by Nitish, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-15, License - CC BY-SA 4.0

#https://stackoverflow.com/questions/56712486/how-to-hide-legend-with-plotly-express-and-plotly
horizontal_bar_fig.update_layout(showlegend=False) #remove the square with variable count

 
''' Define the dash app''' #lecture 13
app = Dash(__name__)

app.layout = html.Div([
    html.H1('Billboard songs overview'),
    #html.P('Entries by year and decade'),
    html.Div([
        dcc.Graph(figure=horizontal_bar_fig),
        dcc.Graph(figure=pie_fig)
    ], style={
        'display': 'grid',
        'gridTemplateColumns': 'repeat(auto-fit, minmax(350px, 1fr))',
        'gap': '5px',
        'fontsize': '16px'
    })
])

if __name__ == '__main__':
    app.run(debug=True)