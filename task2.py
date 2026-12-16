#1. How has the number of distinct artist credits changed over time? (Line chart) #

import pandas as pd 
import plotly.express as px

df = pd.read_csv(r"C:\Users\soona\OneDrive\Desktop\Programming\project\billboard_songs.csv")

t = df.groupby(['Year'], as_index=False)['Artist(s)'].nunique()
t = t.sort_values('Year')

fig = px.line(t, x='Year', y= 'Artist(s)',
              title='Number of distinct artist credits per year (1980–2025)', markers = True, labels={'Artist(s)':'Distinct artist credits'})

fig.write_html("linechart_Artist(s).html")
fig.show()

#2. Which 10 artist credits have appeared most frequently in the Year-End Hot 100? (Bar chart)  #

# First i will make aa Verticle Bar Chart# 

totals = df.groupby('Artist(s)', as_index=False)['Song Title'].count()

totals = totals.sort_values('Song Title', ascending=False)

totals = totals.head(10)

fig = px.bar(totals,x='Artist(s)', y= 'Song Title', title = 'Top 10 most frequent artist credits (1980–2025)', labels={'Song Title':'Number of appearances'})
fig.write_html("VerticalTop10_Artist(s).html")
fig.show()

# Now a horizontal Bar chart #

totals = totals.sort_values('Song Title', ascending=True)

fig = px.bar(totals, x='Song Title', y='Artist(s)', title='Top 10 most frequent artist credits (1980–2025)', orientation='h', labels={'Song Title':'Number of appearances'})
fig.write_html("HorizontalTop10_Artist(s).html")
fig.show()
