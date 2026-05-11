import pandas as pd
import plotly.graph_objects as go

# List of protocols and their corresponding CSV file names
protocols = [
    "curve-finance",
    "chronos",
    "camelot",
    "trader-joe",
    "ramses-exchange",
    "wombat-exchange"
]

# Initialize an empty figure
fig = go.Figure()

# Track maximum value of the 7-day moving average for y-axis range adjustment
max_value = float('-inf')

# Read each CSV file, calculate the 7-day moving average, and add traces to the figure
for protocol in protocols:
    # Load the CSV file
    df = pd.read_csv(f'{protocol}_tvl_data.csv')
    
    # Ensure the 'date' column is of datetime type
    df['date'] = pd.to_datetime(df['date'])
    
    # Sort the data by date
    df = df.sort_values('date')
    
    # Calculate the 7-day moving average
    df['7d_MA'] = df['totalLiquidityUSD'].rolling(window=7).mean()
    
    # Update the maximum value
    current_max = df['7d_MA'].max()
    if current_max > max_value:
        max_value = current_max
    
    # Add a trace for the 7-day moving average
    fig.add_trace(go.Scatter(
        x=df['date'],
        y=df['7d_MA'],
        mode='lines',
        name=f'{protocol.replace("-", " ").title()}'
    ))

# Define the extra space percentage above the maximum value
extra_space_percentage = 0.1  # 10% more space

# Calculate the upper limit of the y-axis
upper_limit = max_value * (1 + extra_space_percentage)

# Add vertical lines for the start and end of the incentive period
fig.add_vline(x='2023-11-02', line=dict(color='black', dash='dash'), name='Start of Incentive Period')
fig.add_vline(x='2024-03-29', line=dict(color='black', dash='dash'), name='End of Incentive Period')

# Add labels at the top of the graph for each section with larger and bold text
fig.add_annotation(
    x='2023-08-15',  # Centered in the "Before Incentive" section
    y=1.1,  # Slightly above the top of the graph
    xref='x',
    yref='paper',
    showarrow=False,
    text='Before Incentive',
    font=dict(size=18, color='black', weight='bold')
)

fig.add_annotation(
    x='2024-01-01',  # Centered in the "During Incentive" section
    y=1.1,
    xref='x',
    yref='paper',
    showarrow=False,
    text='Active Incentive',
    font=dict(size=18, color='black', weight='bold')
)

fig.add_annotation(
    x='2024-04-30',  # Centered in the "After Incentive" section
    y=1.1,
    xref='x',
    yref='paper',
    showarrow=False,
    text='After Incentive',
    font=dict(size=18, color='black', weight='bold')
)

# Update layout of the figure
fig.update_layout(
    title={
        'text': 'Total Value Locked (TVL) Comparison of Incentivized and Non-incentivized Protocols',
        'font': dict(size=30, family='Arial, sans-serif', color='black'),
        'x': 0.5,  # Center the title
        'xanchor': 'center'
    },
    xaxis=dict(
        title={
            'text': "Date",
            'font': dict(size=20, family='Arial, sans-serif', color='black', weight='bold')
        },
        tickfont=dict(size=24, family='Arial, sans-serif', color='black'),
    ),
    yaxis=dict(
        title={
            'text': '7-Day Moving Average of Total Value Locked',
            'font': dict(size=20, family='Arial, sans-serif', color='black', weight='bold')
        },
        tickfont=dict(size=24, family='Arial, sans-serif', color='black'),
        range=[0, upper_limit]  # Adjust y-axis range
    ),
    legend_title={
        'text': 'Protocol',
        'font': dict(size=18, family='Arial, sans-serif', color='black', weight='bold')
    },
    template='plotly_white',
    margin=dict(t=200)  # Adjust top margin to make space for the labels
)

# Save the figure as an HTML file
# fig.write_html('index.html')

# Show the figure
fig.show()
