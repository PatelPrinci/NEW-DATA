import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio

# Define the protocols and their corresponding CSV filenames
protocols = {
    'Camelot': 'camelot.csv',
    'Chronos': 'chronos.csv',
    'Curve': 'curve-finance.csv',
    'Ramses Exchange': 'ramses-exchange.csv',
    'Trader Joe': 'trader-joe.csv',
    # 'Wombat Exchange': 'wombat_exchange.csv'
}

# Prepare DataFrame to hold all fee data
results = []

# Process each protocol's CSV file
for protocol, filename in protocols.items():
    try:
        df = pd.read_csv(filename, parse_dates=['Date'])
        
        # Determine the column name for fees based on the protocol
        if protocol == 'Camelot':
            fee_column = ['Camelot V3', 'Camelot V2']
        elif protocol == 'Chronos':
            fee_column = 'Chronos V1'
        elif protocol == 'Curve':
            fee_column = 'Curve DEX'
        elif protocol == 'Ramses Exchange':
            fee_column = 'Ramses CL'
        elif protocol == 'Trader Joe':
            fee_column = ['Joe V2.1', 'Trader Joe DEX', 'Joe V2']
        elif protocol == 'Wombat Exchange':
            fee_column = 'Wombat Fees'  # Update this if you have specific column names

        # Combine fee columns if necessary
        if isinstance(fee_column, list):
            df['Total Fees'] = df[fee_column].sum(axis=1)
        else:
            df['Total Fees'] = df[fee_column]

        # Calculate 7-day moving average
        df['7-Day MA'] = df['Total Fees'].rolling(window=7, min_periods=1).mean()

        # Append data for plotting
        results.append({'Protocol': protocol, 'Date': df['Date'], '7-Day MA': df['7-Day MA']})

    except FileNotFoundError:
        print(f"File {filename} not found. Skipping.")

# Convert results to DataFrame for plotting
results_df = pd.concat([
    pd.DataFrame({
        'Protocol': protocol,
        'Date': date,
        '7-Day MA': ma
    })
    for protocol, date, ma in zip(protocols.keys(), [r['Date'] for r in results], [r['7-Day MA'] for r in results])
])

# Create a line graph for 7-day moving averages
fig = go.Figure()

for protocol in protocols.keys():
    protocol_df = results_df[results_df['Protocol'] == protocol]
    fig.add_trace(go.Scatter(
        x=protocol_df['Date'],
        y=protocol_df['7-Day MA'],
        mode='lines+markers',
        name=f'{protocol}'
    ))

# Calculate upper limit for y-axis with extra space
max_value = results_df['7-Day MA'].max()
extra_space_percentage = 0.1  # 10% extra space
upper_limit = max_value * (1 + extra_space_percentage)

# Add black dotted lines for specific dates
fig.add_shape(
    type='line',
    x0=pd.to_datetime('2023-11-03'),
    x1=pd.to_datetime('2023-11-03'),
    y0=0,
    y1=upper_limit,
    line=dict(color='black', width=2, dash='dash')
)

fig.add_shape(
    type='line',
    x0=pd.to_datetime('2024-03-28'),
    x1=pd.to_datetime('2024-03-28'),
    y0=0,
    y1=upper_limit,
    line=dict(color='black', width=2, dash='dash')
)

# Add annotations for the three phases with larger and bold text
fig.add_annotation(
    x=pd.to_datetime('2023-07-15'),
    y=upper_limit,
    text='Before Incentive',
    showarrow=False,
    yshift=20,
    font=dict(size=18, color='black', weight='bold')
)

fig.add_annotation(
    x=pd.to_datetime('2024-01-10'),
    y=upper_limit,
    text='During Incentive',
    showarrow=False,
    yshift=20,
    font=dict(size=18, color='black', weight='bold')
)

fig.add_annotation(
    x=pd.to_datetime('2024-06-15'),
    y=upper_limit,
    text='After Incentive',
    showarrow=False,
    yshift=20,
    font=dict(size=18, color='black', weight='bold')
)

# Update layout
fig.update_layout(
    title={
        'text': 'Protocols Fees Comparison of Incentivized and Non-incentivized Protocols',
        'font': dict(size=30, family='Arial, sans-serif', color='black', weight='bold'),
        'x': 0.5,  # Center the title
        'xanchor': 'center'
    },
    xaxis=dict(
        title={
            'text': "Date",
            'font': dict(size=20, family='Arial, sans-serif', color='black', weight='bold')
        },
        tickfont=dict(size=24, family='Arial, sans-serif', color='black'),
        tickformat='%b %Y',  # Format x-axis to show month and year
        tickvals=pd.date_range(start='2023-06-01', end='2024-07-30', freq='MS')  # Show monthly ticks
    ),
    yaxis=dict(
        title={
            'text': "7-Day Moving Average of Protocol Fees",
            'font': dict(size=20, family='Arial, sans-serif', color='black', weight='bold')
        },
        tickfont=dict(size=24, family='Arial, sans-serif', color='black'),
        range=[0, upper_limit]  # Adjust y-axis range
    ),
    template='plotly_white',
    margin=dict(t=200)  # Adjust top margin to make space for the labels
)

# Save and show the plot
fig.write_html('index.html')
fig.show()
