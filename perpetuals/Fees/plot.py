import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio

# Define the protocols and their corresponding CSV filenames
protocols = {
    'MUX_Protocol': 'mux-protocol.csv',
    'HMX': 'hmx.csv',
    'Vertex': 'vertex.csv',
    'GMX': 'GMX.csv',
    # 'Trader Joe': 'trader-joe.csv',
    # 'Wombat Exchange': 'wombat_exchange.csv'
}

# Prepare DataFrame to hold all fee data
results = []

# Process each protocol's CSV file
for protocol, filename in protocols.items():
    try:
        df = pd.read_csv(filename, parse_dates=['Date'])
        
        # Determine the column name for fees based on the protocol
        if protocol == 'MUX_Protocol':
            fee_column = ['MUX Protocol']
        elif protocol == 'HMX':
            fee_column = 'HMX'
        elif protocol == 'Vertex':
            fee_column = 'Vertex'
        elif protocol == 'GMX':
            fee_column = 'GMX V2 Perps'
        # elif protocol == 'Trader Joe':
        #     fee_column = ['Joe V2.1', 'Trader Joe DEX', 'Joe V2']
        # elif protocol == 'Wombat Exchange':
        #     fee_column = 'Wombat Fees'  # Update this if you have specific column names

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

# Add black dotted lines for specific dates
fig.add_shape(
    type='line',
    x0=pd.to_datetime('2023-11-01'),
    x1=pd.to_datetime('2023-11-01'),
    y0=0,
    y1=results_df['7-Day MA'].max(),
    line=dict(color='black', width=2, dash='dash')
)

fig.add_shape(
    type='line',
    x0=pd.to_datetime('2024-03-30'),
    x1=pd.to_datetime('2024-03-30'),
    y0=0,
    y1=results_df['7-Day MA'].max(),
    line=dict(color='black', width=2, dash='dash')
)

# Add annotations for the three phases
fig.add_annotation(
    x=pd.to_datetime('2023-07-15'),
    y=results_df['7-Day MA'].max(),
    text='Before Incentive',
    showarrow=False,
    yshift=20,
    font=dict(size=19,weight='bold')
)

fig.add_annotation(
    x=pd.to_datetime('2024-01-10'),
    y=results_df['7-Day MA'].max(),
    text='During Incentive',
    showarrow=False,
    yshift=20,
    font=dict(size=19, weight='bold')
)

fig.add_annotation(
    x=pd.to_datetime('2024-06-15'),
    y=results_df['7-Day MA'].max(),
    text='After Incentive',
    showarrow=False,
    yshift=20,
    font=dict(size=19,weight='bold')
)

# Update layout
fig.update_layout(
    title={
        'text': 'Protocols Fees Comparison of Incentivized Protocol and Non-Incentivized Protocol',
        'y': 0.95,  # Adjusts the vertical position of the title (0.5 is middle)
        'x': 0.5,   # Centers the title horizontally
        'xanchor': 'center',  # Aligns title to the center
        'yanchor': 'top',     # Aligns title to the top
        'font': dict(size=28, family='Arial, sans-serif', color='black', weight='bold')  # Sets the font properties
    },
    xaxis=dict(
        title="Date",
        title_font=dict(size=20, family='Arial, sans-serif', color='black', weight='bold'),
        tickfont=dict(size=24, family='Arial, sans-serif', color='black', weight='bold'),
        tickformat='%b %Y',  # Format x-axis to show month and year
        tickvals=pd.date_range(start='2023-06-01', end='2024-07-30', freq='MS')  # Show monthly ticks
    ),
    yaxis=dict(
        title="7-Day Moving Average of Protocol Fees",
        title_font=dict(size=20, family='Arial, sans-serif', color='black', weight='bold'),
        tickfont=dict(size=24, family='Arial, sans-serif', color='black', weight='bold'),
    )
)


# Save and show the plot
pio.write_html(fig, 'index.html')
fig.show()