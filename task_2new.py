import pandas as pd 
import plotly.express as px 


#find the csv file 
billboard = pd.read_csv("billboard_songs.csv")

#find total apperances of each artist in the dataset  
totals = billboard.groupby("Artist(s)", as_index = False).size()

#renaming the colum "size" to appearances as it better describes the data we are examinging
totals = totals.rename(columns={"size":"Appearances"})

#sorting the data after total apperances of each artist 
totals = totals.sort_values ("Appearances", ascending= False)

#finding the total 
top5 = totals.head(5)

others = totals.iloc[5:]["Appearances"].sum()

others_df = pd.DataFrame({
    "Artist(s)": ["Others"], 
    "Appearances" : [others]

})

pie_data = pd.concat([top5, others_df], ignore_index = True)

fig = px.pie(pie_data, names = "Artist(s)", values = "Appearances", title = "The top five most frequently featured artists on the Billboard top 100 list between 1980 and 2025")

fig.write_html("pie_chart.html")
fig.show()


