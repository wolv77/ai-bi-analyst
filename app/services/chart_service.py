import plotly.express as px


def create_chart(df):
    """
    Automatically create a chart from query results.
    """

    if len(df.columns) < 2:
        return None

    x_col = df.columns[0]
    y_col = df.columns[1]

    fig = px.bar(
        df,
        x=x_col,
        y=y_col,
        title=f"{y_col} by {x_col}"
    )

    return fig.to_json()