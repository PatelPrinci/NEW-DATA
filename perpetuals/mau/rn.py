import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the data
file_path = 'nr.csv'
df = pd.read_csv(file_path)

# Convert 'month' to datetime
df['month'] = pd.to_datetime(df['month'])

# Define the phase ranges
pre_incentive_start = pd.Timestamp('2023-06-09')
pre_incentive_end = pd.Timestamp('2023-11-02')
active_incentive_start = pd.Timestamp('2023-11-03')
active_incentive_end = pd.Timestamp('2024-03-29')
post_incentive_start = pd.Timestamp('2024-03-30')
post_incentive_end = pd.Timestamp('2024-08-23')

# Define a function to categorize phases
def categorize_phase(row):
    if pre_incentive_start <= row['month'] <= pre_incentive_end:
        return 'Pre-incentive'
    elif active_incentive_start <= row['month'] <= active_incentive_end:
        return 'Active-incentive'
    elif post_incentive_start <= row['month'] <= post_incentive_end:
        return 'Post-incentive'
    else:
        return None

# Apply the function to create a 'phase' column
df['phase'] = df.apply(categorize_phase, axis=1)

# Filter out rows that don't fall into any phase
df = df.dropna(subset=['phase'])

# Calculate average ma_mau for each protocol in each phase
avg_ma_mau = df.groupby(['protocol', 'phase'])['ma_mau'].mean().reset_index()

# Plotting with Plotly
fig = px.bar(avg_ma_mau, x='protocol', y='ma_mau', color='phase',
             barmode='group',
             labels={'ma_mau': 'Average MAU (30-day MA)', 'protocol': 'Protocol'},
             title='Average MA MAU in Different Phases for Each Protocol',
             color_discrete_map={
                 'Pre-incentive': '#123869',
                 'Active-incentive': '#BDD5F4',
                 'Post-incentive': '#12AAFF'
             })

# Customize fonts and layout
fig.update_layout(
    font=dict(size=16, color='black', family='Arial'),
    title=dict(
        text='  MAU comparison of Non-incentive protocol',
        font=dict(size=24, color='black', family='Arial', weight='bold'),
        x=0.5,
        y=0.95,  # Adds space at the top
        xanchor='center',
        yanchor='top'
    ),
    xaxis_title=dict(text='Protocol', font=dict(size=25, color='black', weight='bold')),
    yaxis_title=dict(text='Average MAU (30-day MA)', font=dict(size=22, color='black', weight='bold')),
    
    # Customize tick font size and boldness for x and y axes
    xaxis=dict(
        tickfont=dict(size=18, color='black', weight='bold')  # Increase and bold x-axis values
    ),
    yaxis=dict(
        range=[0, avg_ma_mau['ma_mau'].max() * 1.2],  # Adjust y-axis with extra space
        tickfont=dict(size=18, color='black', weight='bold')  # Increase and bold y-axis values
    ),
    
    legend_title=dict(text='Phase', font=dict(size=25, color='black', weight='bold')),
    bargap=0.2  # Add some gap between bars for better visibility
)

# Customize bar width and text appearance
fig.update_traces(
    marker_line_width=1.5,  # Thicker bar border
    textfont_size=16,  # Larger font for values
)

# Show the graph
fig.show()
