# import pandas as pd
# from dash import Dash, dcc, html
# import plotly.express as px

# # Load data
# df = pd.read_csv("outputs.csv")

# # Convert date column
# df["date"] = pd.to_datetime(df["date"])

# # Aggregate total sales per day
# daily_sales = (
#     df.groupby("date", as_index=False)["sales"]
#       .sum()
#       .sort_values("date")
# )

# # Create line chart
# fig = px.line(
#     daily_sales,
#     x="date",
#     y="sales",
#     title="Pink Morsel Sales Over Time"
# )

# # Add axis labels
# fig.update_layout(
#     xaxis_title="Date",
#     yaxis_title="Total Sales ($)"
# )

# # Add vertical line for price increase
# fig.add_shape(
#     type="line",
#     x0="2021-01-15",
#     x1="2021-01-15",
#     y0=0,
#     y1=daily_sales["sales"].max(),
#     line=dict(dash="dash")
# )

# fig.add_annotation(
#     x="2021-01-15",
#     y=daily_sales["sales"].max(),
#     text="Price Increase (Jan 15, 2021)",
#     showarrow=True,
#     arrowhead=1
# )

# # Create Dash app
# app = Dash(__name__)

# app.layout = html.Div(
#     children=[
#         html.H1(
#             "Pink Morsel Sales Visualiser",
#             style={"textAlign": "center"}
#         ),

#         dcc.Graph(figure=fig)
#     ]
# )

# if __name__ == "__main__":
#     app.run(debug=True)



# app.py - Complete corrected version

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, html, dcc

# 1. Load data
try:
    # Try to load the data
    daily_sales = pd.read_csv('outputs.csv')
    
    # Ensure proper date parsing if your CSV has a date column
    if 'date' in daily_sales.columns:
        daily_sales['date'] = pd.to_datetime(daily_sales['date'])
    
except FileNotFoundError:
    print("Error: outputs.csv file not found!")
    # Create sample data structure for demonstration
    daily_sales = pd.DataFrame({
        'date': pd.date_range(start='2021-01-01', end='2021-12-31', freq='D'),
        'sales': [100 + i * 2 + (i % 7) * 10 for i in range(365)]
    })

# 2. Create the figure
fig = px.line(daily_sales, x='date', y='sales', title='Pink Morsel Sales Over Time')

# 3. Add annotation for price increase
max_sales = daily_sales['sales'].max()

fig.add_annotation(
    x="2021-01-15",
    y=max_sales,
    text="Price Increase (Jan 15, 2021)",
    showarrow=True,
    arrowhead=1,
    ax=0,
    ay=-40  # Adjust arrow position
)

# Optional: Add a vertical line at the price increase date
fig.add_vline(
    x="2021-01-15",
    line_width=2,
    line_dash="dash",
    line_color="red",
    opacity=0.5
)

# 4. Update layout
fig.update_layout(
    xaxis_title="Date",
    yaxis_title="Sales",
    title_x=0.5  # Center the title
)

# 5. Create Dash app
app = Dash(__name__)

app.layout = html.Div(
    children=[
        html.H1(
            "Pink Morsel Sales Visualizer",
            style={"textAlign": "center"}
        ),
        dcc.Graph(figure=fig)
    ]
)

if __name__ == "__main__":
    app.run(debug=True)