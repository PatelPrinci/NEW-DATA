import plotly.graph_objects as go
import pandas as pd
import plotly.io as pio

# Load the CSV file into a DataFrame
df = pd.read_csv('r.csv')

# Create a bar for each protocol and each phase
fig = go.Figure()

# Define colors for phases
phase_colors = {
    'Pre-incentive Phase': '#123869',
    'Active Phase': '#BDD5F4',
    'Post-incentive Phase': '#12AAFF'
}

# Add a bar trace for each phase
for phase, color in phase_colors.items():
    phase_df = df[df['phase'] == phase]
    fig.add_trace(
        go.Bar(
            x=phase_df['protocol'],
            y=phase_df['transaction_count'],
            name=phase,
            marker_color=color
        )
    )

# Update layout with compact settings
fig.update_layout(
    title={
        'text': 'Transaction Count Comparison',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 18, 'family': 'Arial', 'weight': 'bold'}  # Reduced title font size
    },
    xaxis_title={
        'text': 'Protocol',
        'font': {'size': 14, 'family': 'Arial'}  # Reduced x-axis title font size
    },
    yaxis_title={
        'text': 'Transaction Count',
        'font': {'size': 14, 'family': 'Arial'}  # Reduced y-axis title font size
    },
    xaxis=dict(
        tickfont=dict(size=12, family='Arial'),  # Reduced x-axis tick label font size
        categoryorder='total descending'
    ),
    yaxis=dict(
        tickfont=dict(size=12, family='Arial'),  # Reduced y-axis tick label font size
        range=[0, df['transaction_count'].max() * 1.1]  # Slightly smaller extra space
    ),
    barmode='group',
    height=500,  # Reduced height for compact view
    autosize=True,
    margin=dict(l=30, r=30, t=70, b=40)  # Reduced margins
)

# Show the figure in a web browser
pio.show(fig)
fig.write_html("user_migration_radar_chart.html")
