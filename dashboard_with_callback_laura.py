from dash import Dash, html, dcc, Input, Output
import plotly.express as px
import pandas as pd
from wordcloud import WordCloud, STOPWORDS

df = pd.read_csv('data.csv')

app = Dash(__name__)

app.layout = html.Div([
    html.H1('Sales overview'),
    html.P('Revenue and units'),

    dcc.Dropdown(
        id='region',
        options=['All', 'North', 'South'],
        value='All',
        clearable=False
    ),

    dcc.RadioItems(
        id='metric',
        options=['Revenue', 'Units'],
        value='Revenue',
        inline=True
    ),

    dcc.RangeSlider(
        id='months',
        min=1, max=6,
        step=1,
        value=[1, 6],
        allowCross=False,
        marks={i: str(i) for i in range(1, 7)}
    ),

    html.Div(
        [
            dcc.Graph(id='barchart'),    # bar chart
            dcc.Graph(id='linechart'),   # line chart
            dcc.Graph(id='piechart'),    # pie chart
            dcc.Graph(id='wordcloud'),   # word cloud
        ],
        style={
            'display': 'grid',
            'gridTemplateColumns': '1fr 1fr',
            'gap': '16px'
        }
    )
])


@app.callback(
    Output('barchart', 'figure'),
    Output('linechart', 'figure'),
    Output('piechart', 'figure'),
    Output('wordcloud', 'figure'),
    Input('region', 'value'),
    Input('metric', 'value'),
    Input('months', 'value')
)
def update_charts(region, metric, months):

    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month #convert data type to a suitable data type

    # Filter by region
    filtered = df if region == 'All' else df[df['Region'] == region]
    #if region == all, keep the data at it is, if not, filter our original data by the region the user chooses
    # ex: if the user filters north

    # Filter by selected month range
    filtered = filtered[filtered['Month'].between(months[0], months[1])]
    # the user can't use more than 2 months, the range is: 0 as the starting month and 1 as the ending month
    # the between is because I want it to select the data in between

    # Now we can agreggate the data with group.by, it has to be after converting data and filtering.
    # The difference with this group.by is that we are adding the parameter metric (conatained revenue, units)
    totals = filtered.groupby('Category', as_index=False)[metric].sum()

    # Create the bar chart using Plotly
    fig1 = px.bar(
        totals, x='Category', y=metric, #the first parameter of bar chart is totals, and we give y=metric so the user can pick revenue or units
        title=f'{metric} by Category', color='Category' #the title will be updated depending on the metric
    )

    # Create the line chart using Plotly Express
    t = filtered.groupby(['Date', 'Category'], as_index=False)[metric].sum()
    t = t.sort_values('Date')
    fig2 = px.line(
        t, x='Date', y=metric, color='Category',
        title=f'{metric} Over Time', markers=True
    )
    fig2.update_xaxes(tickformat='%b %Y', dtick='M1', tickangle=30) #months, year, 30 degre angle

    # Create the pie chart using Plotly Express
    fig3 = px.pie(
        totals, names='Category', values=metric,
        color='Category', title=f'{metric} by Category'
    )

    # Create the Word Cloud
    text = ' '.join(df['Category'].dropna().astype(str)) #it won't change with the different options, it doesn't have to be updated
    cloud = WordCloud(
        width=800, height=400, background_color='white',
        random_state=42, collocations=False,
        stopwords=STOPWORDS
    ).generate(text)

    fig4 = px.imshow(cloud.to_array(), title='Most Frequent Words in Category Column') #instead of plt.imshow?
    fig4.update_xaxes(visible=False)
    fig4.update_yaxes(visible=False)

    return fig1, fig2, fig3, fig4


if __name__ == '__main__':
    app.run(debug=True)