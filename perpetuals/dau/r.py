import pandas as pd
import plotly.express as px

# Load the data
df = pd.read_csv('r.csv')

# Ensure correct phase names by checking your CSV file
# print(df['phase'].unique())  # This will help you identify the exact phase names in your data

# Define a custom color map for the phases
custom_color_map = {
    'pre_incentive': '#123869',      # Custom color for pre-incentive
    'active phase': '#BDD5F4',             # Custom color for active phase
    'post-incentive phase': '#12AAFF'                # Custom color for post phase
}

# Create a bar plot using Plotly Express with custom colors for each phase
fig = px.bar(
    df,
    x='protocol',
    y='average_ma_dau',
    color='phase',
    color_discrete_map=custom_color_map,  # Assign the custom colors
    barmode='group',
    labels={'average_ma_dau': 'Average MA DAU', 'protocol': 'Protocol'},
    title='Average MA DAU by Protocol and Phase'
)

# Update layout for larger and bold text
fig.update_layout(
    title={
        'text': 'DAU comparison of Incentivized protocol',
        'x': 0.5,  # Center the title
        'xanchor': 'center',
        'font': {'size': 24, 'family': 'Arial', 'weight': 'bold'}
        },
    xaxis_title=dict(text='Protocol', font=dict(size=18, family='Arial Black')),
    yaxis_title=dict(text='7-day moving average DAU', font=dict(size=18, family='Arial Black')),
    xaxis=dict(title_font_size=18, tickfont=dict(size=18, family='Arial Black')),
    yaxis=dict(title_font_size=18, tickfont=dict(size=18, family='Arial Black')),
    margin=dict(t=100)  # Add more space at the top
)

# Show the plot in the default web browser
fig.show()
fig.write_html("index.html")
