import plotly.express as px
from dash import Dash, dcc, html

app = Dash() # Inicializa la aplicación Dash

datos = px.data.tips()

mi_figura = px.pie(datos, values='tip', names='sex')

datos_gap = px.data.gapminder()
datos_usa = datos_gap[datos_gap['country'] == 'United States']

figura_barras = px.bar(
    datos_usa,
    x='year',
    y='pop',
    title='Población de Estados Unidos (1952 - 2007)',
    labels={'year': 'Año', 'pop': 'Población'},
)

app.layout = html.Div([
    html.H1("Aplicación usando Dash"),
    dcc.Graph(figure=mi_figura),
    dcc.Graph(figure=figura_barras)
])
if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)
