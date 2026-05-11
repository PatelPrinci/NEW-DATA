import plotly.graph_objects as go
import pandas as pd
import plotly.io as pio

# Load the CSV file into a DataFrame
df = pd.read_csv('nr.csv')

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

# Calculate max value for y-axis and add extra space
max_y = df['transaction_count'].max()
y_axis_range = [0, max_y * 1.2]  # Adjust the multiplier (1.2) for more or less space

# Update layout
fig.update_layout(
    title={
        'text': 'Transaction Count comparison of Non-incentivized protocol',
        'x': 0.5,  # Center the title
        'xanchor': 'center',
        'font': {'size': 24, 'family': 'Arial', 'weight': 'bold'}  # Title font size and style
    },
    xaxis_title={
        'text': 'Protocol',
        'font': {'size': 20, 'family': 'Arial', 'weight': 'bold'}  # X-axis title font size and style
    },
    yaxis_title={
        'text': 'Transaction Count',
        'font': {'size': 20, 'family': 'Arial', 'weight': 'bold'}  # Y-axis title font size and style
    },
    xaxis=dict(
        tickfont=dict(size=16, family='Arial', weight='bold'),  # X-axis tick label font size and style
        categoryorder='total descending'  # Optional: Sort protocols by total transaction count
    ),
    yaxis=dict(
        tickfont=dict(size=16, family='Arial', weight='bold'),  # Y-axis tick label font size and style
        range=y_axis_range  # Set y-axis range with extra space
    ),
    barmode='group',
    height=800,  # Increase height to use more screen space
    width=1500,  # Increase width to use more screen space
    autosize=True,  # Make the layout responsive to browser size
    margin=dict(l=50, r=50, t=100, b=50)  # Adjust margins if needed
)

# Show the figure in a web browser
pio.show(fig)
fig.write_html("user_migration_radar_chart.html")
