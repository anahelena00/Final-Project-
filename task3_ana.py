import pandas as pd             # to be able to create the table (DataFrame) and save the CSV
import requests                 # to be able to download from the webpage
from io import StringIO         # it turns a string into an in-memory "file" that pandas can read from
import time                     # so the waiting time will work
import plotly.express as px         # to be able to create the visualizations
from dash import Dash, html, dcc, Input, Output  # to be able to create the dashboard

""" Develop an interactive dashboard using Plotly and Dash with filters for:
 ● Year range (1980 - 2025)
 ● Artist
 ● Rank range (1 - 100)
 All visualizations should update when users change these filters"""
 
### Sources: 
""" 
Spacing:
https://stackoverflow.com/questions/66533471/dash-plotly-bootstrap-number-input-placing 

This one actually worked. added a line break to get some spacing
https://www.geeksforgeeks.org/python/introduction-to-dash-in-python/

#Goes to the feature and counts the occurences and returns the top 10: 
# https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.count.html
#https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.head.html
#https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html


"""

df= pd.read_csv("billboard_songs (1).csv")
min_year = df['Year'].min()
max_year = df['Year'].max() 


### Setting the app itself
''' Define the dash app''' #lecture 13
app = Dash(__name__)

def get_top10_artists_by_rank(df):
    artists_options = df.groupby('Artist(s)', as_index=False)['Rank'].min()
    artists_options = artists_options.sort_values('Rank', ascending=True).head(100)
    return artists_options['Artist(s)'] #get the 10 highest ranked artists for dropdown


app.layout = html.Div([
    html.H1('Billboard songs overview'),
    #html.P('Entries by year and decade'),
    dcc.RangeSlider(
            id='years',
            min=min_year, max=max_year,
            step=1,
            value=[min_year, max_year],
            allowCross=False,
            marks={i: str(i) for i in range(min_year, max_year + 1,5)}
        ),
    
    html.Br(),
    
    dcc.RangeSlider(
                id='rank',
                min=1, max=100,
                step=1,
                value=[1, 100],
                allowCross=False,
                marks={i: str(i) for i in range(1, 101, 10)}
            ),
    
    dcc.Dropdown(
            id='artist',
            options=get_top10_artists_by_rank(df),
            value=[],
            # with the help of this website:
            # https://dash.plotly.com/dash-core-components/dropdown
            # I wanted the option to select more than one artist
            #  keeps a dropdown open after the user selects
            closeOnSelect=False,
            multi=True
        ),
    
    html.Div([
        dcc.Graph(id='distinct_line_plot'),
        dcc.Graph(id='top_artists_bar_chart'),
        dcc.Graph(id='N_apperances_each_artist_pie_chart'),
        dcc.Graph(id='top_artists_horizontal_chart'),
    ], style={
        'display': 'grid',
        'gridTemplateColumns': '1fr 1fr',
        'gap': '16px'
    }),    
 
])
@app.callback(
    Output('artist', 'options'),
    Output('distinct_line_plot', 'figure'),
    Output('top_artists_bar_chart', 'figure'),
    Output('N_apperances_each_artist_pie_chart', 'figure'),
    Output('top_artists_horizontal_chart', 'figure'),
    Input('years', 'value'),
    Input('rank', 'value'),
    Input('artist', 'value')
)

def update_charts(years, rank, artist):
    # filter for the years we want. 
    #inside [] we have a boolean aligned list true or false 
    # depending on whether or not it is in our range
    #df  outside only takes the ones that are true
    filtered = df[df['Year'].between(years[0], years[1])]
    
    # filter for the rank we want.
    # we dont want to override the previous one so we make changes on it
    filtered = filtered[filtered['Rank'].between(rank[0], rank[1])]
    
    artist_options = get_top10_artists_by_rank(filtered)
    
    #the artists that show up will depend on the filters
    if artist:
        filtered = filtered[filtered['Artist(s)'].isin(artist)]
    
    
    ### Setting the type of graphs we want
    N_artists_per_year = filtered.groupby(['Year'], as_index=False)['Artist(s)'].nunique()
    N_artists_per_year = N_artists_per_year.sort_values('Year')

    distinct_line_plot = px.line(N_artists_per_year, x='Year', y= 'Artist(s)',
              title='Number of distinct artist credits per year (1980–2025)', markers = True, labels={'Artist(s)':'Distinct artist credits'})



    top_artists = filtered.groupby('Artist(s)', as_index=False)['Song Title'].count()
    top_artists = top_artists.sort_values('Song Title', ascending=False)
    top_artists = top_artists.head(10)

    top_artists_bar_chart = px.bar(top_artists, x='Artist(s)', y='Song Title', title='Top 10 most frequent artist credits (1980–2025)', labels={'Song Title':'Number of appearances'})
    top_artists_bar_chart.write_html("VerticalTop10_Artist(s).html")



    top_artists_horizontal = top_artists.sort_values('Song Title', ascending=True)
    top_artists_horizontal_chart = px.bar(top_artists_horizontal, x='Song Title', y='Artist(s)', title='Top 10 most frequent artist credits (1980–2025)', orientation='h', labels={'Song Title':'Number of appearances'})



    #find total apperances of each artist in the dataset  
    N_apperances_each_artist = filtered.groupby("Artist(s)", as_index = False).size()

    #renaming the colum "size" to appearances as it better describes the data we are examinging
    N_apperances_each_artist = N_apperances_each_artist.rename(columns={"size":"Appearances"})

    #sorting the data after total apperances of each artist 
    N_apperances_each_artist = N_apperances_each_artist.sort_values ("Appearances", ascending= False)

    #finding the total 
    top5_by_N_apperances = N_apperances_each_artist.head(5)

    others_N_apperances = N_apperances_each_artist.iloc[5:]["Appearances"].sum()

    others_N_apperance_df = pd.DataFrame({"Artist(s)": ["Others"], "Appearances" : [others_N_apperances]})

    pie_data = pd.concat([top5_by_N_apperances, others_N_apperance_df], ignore_index = True)

    N_apperances_each_artist_pie_chart = px.pie(pie_data, names = "Artist(s)", values = "Appearances", title = "The top five most frequently featured artists on the Billboard top 100 list between 1980 and 2025")

    
    
    return artist_options, distinct_line_plot, top_artists_bar_chart, N_apperances_each_artist_pie_chart, top_artists_horizontal_chart

if __name__ == '__main__':
    app.run(debug=True)