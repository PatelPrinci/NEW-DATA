import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio 

# Load the CSV data
df = pd.read_csv('nr.csv')

# Extract data from the DataFrame
projects = df['project_name']
pre_incentive = df['Pre-incentive']
active_incentive = df['Active-incentive']
post_incentive = df['Post-incentive']

# Determine the maximum y value and add a gap
max_value = max(df[['Pre-incentive', 'Active-incentive', 'Post-incentive']].max())
y_max_with_gap = max_value * 1.2  # Add 20% to the max value for gap

# Create the figure
fig = go.Figure()

# Add bars for each phase
fig.add_trace(go.Bar(
    x=projects,
    y=pre_incentive,
    name='Pre-incentive',
    marker_color='#123869'
))

fig.add_trace(go.Bar(
    x=projects,
    y=active_incentive,
    name='Active-incentive',
    marker_color='#BDD5F4'
))

fig.add_trace(go.Bar(
    x=projects,
    y=post_incentive,
    name='Post-incentive',
    marker_color='#12AAFF'
))

# Update layout with larger and bolder fonts using 'weight' instead of 'bold'
fig.update_layout(
    title={
        'text': "Transaction Count comparison of Non-incentivized protocol",
        'x': 0.5,
        'xanchor': 'center',
        'yanchor': 'top',
        'font': {'size': 24, 'color': 'black', 'family': 'Arial', 'weight': 'bold'}
    },
    xaxis_title={
        'text': "Protocol",
        'font': {'size': 22, 'weight': 'bold'}
    },
    yaxis_title={
        'text': "7-day Moving Average of TC",
        'font': {'size': 22, 'weight': 'bold'}
    },
    xaxis_tickfont={'size': 19, 'weight': 'bold'},
    yaxis_tickfont={'size': 19, 'weight': 'bold'},
    barmode='group',
    yaxis_range=[0, y_max_with_gap],  # Extend y-axis to add gap
)

# Show the figure in the web browser
fig.show()
pio.write_html(fig, file='index.html') 