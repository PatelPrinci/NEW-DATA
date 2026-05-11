import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import plotly.graph_objs as go
import plotly.io as pio
import os
# Load TVL data
df = pd.read_csv('TVL_data.csv')

# Convert 'date' to datetime format
df['date'] = pd.to_datetime(df['date'])

# Define incentive and non-incentive protocols
incentive_protocols = ['Rodeo', 'Umami Finance']
non_incentive_protocols = ['Equilibria', 'Vaultka', 'Wombex-Finance']

# Define time periods
pre_incentive_start = '2023-06-06'
pre_incentive_end = '2023-11-02'
during_incentive_start = '2023-11-03'
during_incentive_end = '2024-03-29'
post_incentive_start = '2024-03-30'
post_incentive_end = '2024-08-23'

# Filter data by periods
df_pre_incentive = df[(df['date'] >= pre_incentive_start) & (df['date'] <= pre_incentive_end)]
df_during_incentive = df[(df['date'] >= during_incentive_start) & (df['date'] <= during_incentive_end)]
df_post_incentive = df[(df['date'] >= post_incentive_start) & (df['date'] <= post_incentive_end)]

# Separate non-incentive protocols' data in the pre-incentive phase
df_non_incentive_pre = df_pre_incentive[df_pre_incentive['protocol'].isin(non_incentive_protocols)]

# Calculate the average TVL for non-incentive protocols in the pre-incentive phase
non_incentive_tvl_avg = df_non_incentive_pre.groupby('date').agg({'totalLiquidityUSD': 'mean'}).reset_index()

# Loop over each incentive protocol to generate synthetic predictions and plot
for protocol in incentive_protocols:
    # Filter data for the current incentive protocol
    df_incentive_pre = df_pre_incentive[df_pre_incentive['protocol'] == protocol]
    df_incentive_during = df_during_incentive[df_during_incentive['protocol'] == protocol]
    df_incentive_post = df_post_incentive[df_post_incentive['protocol'] == protocol]

    # Prepare training data using non-incentive TVL as features to predict the incentive protocol's TVL
    model = LinearRegression()
    X_train = np.array(non_incentive_tvl_avg['totalLiquidityUSD']).reshape(-1, 1)
    y_train = df_incentive_pre['totalLiquidityUSD'].values

    # Train the model on pre-incentive data
    model.fit(X_train, y_train)

    # Predict TVL for pre, during, and post-incentive periods
    non_incentive_pre = df_pre_incentive[df_pre_incentive['protocol'].isin(non_incentive_protocols)]
    non_incentive_during = df_during_incentive[df_during_incentive['protocol'].isin(non_incentive_protocols)]
    non_incentive_post = df_post_incentive[df_post_incentive['protocol'].isin(non_incentive_protocols)]

    # Calculate average TVL for non-incentive protocols in each phase
    non_incentive_tvl_pre = non_incentive_pre.groupby('date')['totalLiquidityUSD'].mean().values.reshape(-1, 1)
    non_incentive_tvl_during = non_incentive_during.groupby('date')['totalLiquidityUSD'].mean().values.reshape(-1, 1)
    non_incentive_tvl_post = non_incentive_post.groupby('date')['totalLiquidityUSD'].mean().values.reshape(-1, 1)

    # Predict TVL
    predicted_tvl_pre = model.predict(non_incentive_tvl_pre)
    predicted_tvl_during = model.predict(non_incentive_tvl_during)
    predicted_tvl_post = model.predict(non_incentive_tvl_post)

    # Actual TVL for incentive protocol in each phase
    actual_tvl_pre = df_incentive_pre['totalLiquidityUSD'].values
    actual_tvl_during = df_incentive_during['totalLiquidityUSD'].values
    actual_tvl_post = df_incentive_post['totalLiquidityUSD'].values

    # Plot comparison for each phase
    fig = go.Figure()
    
    # Add traces for actual and predicted TVL in pre-incentive period
    fig.add_trace(go.Scatter(x=df_incentive_pre['date'], y=predicted_tvl_pre, mode='lines', name='Predicted TVL (Pre-Incentive)', line=dict(color='orange', dash='dot')))
    fig.add_trace(go.Scatter(x=df_incentive_pre['date'], y=actual_tvl_pre, mode='lines', name='Actual TVL (Pre-Incentive)', line=dict(color='blue', dash='dot')))
    
    # Add traces for actual and predicted TVL in during-incentive period
    fig.add_trace(go.Scatter(x=df_incentive_during['date'], y=predicted_tvl_during, mode='lines', name='Predicted TVL (During Incentive)', line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=df_incentive_during['date'], y=actual_tvl_during, mode='lines', name='Actual TVL (During Incentive)', line=dict(color='blue')))
    
    # Add traces for actual and predicted TVL in post-incentive period
    fig.add_trace(go.Scatter(x=df_incentive_post['date'], y=predicted_tvl_post, mode='lines', name='Predicted TVL (Post Incentive)', line=dict(color='orange', dash='dash')))
    fig.add_trace(go.Scatter(x=df_incentive_post['date'], y=actual_tvl_post, mode='lines', name='Actual TVL (Post Incentive)', line=dict(color='blue', dash='dash')))
    
    # Highlight the during-incentive period with a shaded background
    fig.add_shape(
        type="rect",
        x0=during_incentive_start,
        x1=during_incentive_end,
        y0=0,
        y1=1,
        xref="x",
        yref="paper",
        fillcolor="green",
        opacity=0.3,
        layer="below",
        line_width=0,
        name="Incentive Phase"
    )

    # Add annotations for each phase
    fig.add_annotation(x='2023-09-20', y=1.05, xref='x', yref='paper', text='Pre-Incentive Phase', showarrow=False, font=dict(size=24, color="black"))
    fig.add_annotation(x='2024-01-15', y=1.05, xref='x', yref='paper', text='During Incentive Phase', showarrow=False, font=dict(size=24, color="black"))
    fig.add_annotation(x='2024-06-01', y=1.05, xref='x', yref='paper', text='Post-Incentive Phase', showarrow=False, font=dict(size=24, color="black"))

    # Set title and labels with increased font size and bold text
    fig.update_layout(
        title=f"TVL Synthetic Analysis for {protocol}",
        title_font=dict(size=28, family="Arial", color="black", weight='bold'),
        xaxis=dict(
            title="Date",
            title_font=dict(size=28, family="Arial", color="black"),
            tickfont=dict(size=22, family="Arial", color="black")
        ),
        yaxis=dict(
            title="TVL (USD)",
            title_font=dict(size=28, family="Arial", color="black"),
            tickfont=dict(size=22, family="Arial", color="black")
        ),
        barmode='group',
    )
            # Create directory for each protocol and save HTML
    directory = protocol.replace(" ", "_")  # Replace spaces with underscores for folder names
    os.makedirs(directory, exist_ok=True)
    file_path = os.path.join(directory, 'index.html')
    pio.write_html(fig, file=file_path, auto_open=False)

    print("HTML files have been saved for each protocol.")

    # Display plot in browser
    pio.show(fig)
