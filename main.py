from dash import Dash, html,dcc
#create a Dash application

app = Dash(__name__)

#define the layout of the application

app.layout = html.Div(children=[

html.H1('my dashborad!'),
dcc.Graph(
    id='my-graph',
    figure={
        'data': [
            {'x': [1, 2, 3], 'y': [4, 1, 2], 'type': 'bar', 'name': 'bar chart'},
            {'x':[1,2,3],'y':[2,4,5], 'type': 'line', 'name': 'line chart'},


        ],
        'layout': {
            'title': 'Dash Data Visualization',
            'xaxis': {'title': 'X Axis Title'},
            'yaxis': {'title': 'Y Axis Title'}
        }
    }
)

])
if __name__ == '__main__':
    app.run(debug=True)
