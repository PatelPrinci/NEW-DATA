import pandas as pd
import plotly.graph_objects as go

# Load the data
df = pd.read_csv('urr.csv')

# Define colors
colors = [ '#12AAFF', 'rgba(204, 204, 255, .9)', 'rgba(153, 153, 255, .9)', 'rgba(102, 102, 255, .9)','#123869']

# Create a radial bar chart
fig = go.Figure()

for index, row in df.iterrows():
    fig.add_trace(go.Barpolar(
        r=[row['user_retention_rate']],
        theta=[row['protocol']],
        name=row['protocol'],
        marker=dict(color=colors[index % len(colors)])  # Use color shades
    ))

# Update layout
fig.update_layout(
    title={
        'text': 'User Retention Rate comparison of Incentivized and Non-incentivized protocol',
        'x': 0.5,
        'xanchor': 'center',
        'font': dict(size=24, color='black', family='Arial', weight='bold')
    },
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, 100],
            tickfont=dict(size=20, family='Arial', color='black'),
            title=dict(text='Retention Rate (%)', font=dict(size=18, family='Arial', color='black', weight='bold'))
        ),
        angularaxis=dict(
            tickfont=dict(size=26, family='Arial', color='black', weight='bold')
        )
    ),
    showlegend=True
)

# Save to HTML
# fig.write_html('retention_rate_radial_bar_chart.html')
fig.show()
fig.write_html("user_migration_radar_chart.html")
