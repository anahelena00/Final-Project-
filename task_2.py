import pandas as pd 
import plotly.express as px 


#find the csv file 
billboard = pd.read_csv("billboard_songs.csv")

#print(billboard)

#task 2(1) What percentage of chart appearances belongs to the five most frequent artist credits compared with all others? (Pie chart)

#find top 5 most frequent artist credits 

artists = billboard["Artist(s)"].value_counts()
top5 = artists.head(5)
print(top5)

#find the sum of other artists mention frequency 
others = sum(artists.iloc[5:])


#piechart
df = pd.read_csv("billboard_songs.csv")

fig = px.pie(top5, names = "Artists", values = others, 
             title= "artists as a whole")