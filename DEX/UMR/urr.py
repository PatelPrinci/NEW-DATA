import plotly.graph_objects as go

# Data
protocols = ['Camelot', 'Ramses', 'Trader Joe']
user_migration_rate = [40, 27, 29]

# Create the radar chart using Scatterpolar
fig = go.Figure()

# Add the trace
fig.add_trace(go.Scatterpolar(
    r=user_migration_rate,  # Radial data (user migration rates)
    theta=protocols,  # Angular data (protocol names)
    fill='toself',  # Fill the area under the line
    mode='lines+markers',  # Show lines and markers
    marker=dict(size=10, color='#12AAFF'),  # Customize marker size and color
    line=dict(color='#12AAFF', width=2),  # Customize line color and width
))

fig.update_layout(
    polar=dict(

        bgcolor='white',  # Set background to white
        radialaxis=dict(
            visible=True,  # Show radial axis
            range=[0, 50],  # Set range for the radial axis
            gridcolor='black',  # Set radial grid lines to black
            linecolor='black',  # Set the outermost circle border to black
            tickfont=dict(size=20, family='Arial', weight='bold'),  # Font size and bold for the radial ticks
            title=dict(text='User Migration Rate', font=dict(size=22, weight='bold'))
        ),
        angularaxis=dict(
            gridcolor='black',  # Set angular grid lines to black
            tickfont=dict(size=24, family='Arial', weight='bold')  # Font size and bold for the angular axis (protocol names)
        )
    )
)



# Update the layout with larger and bold fonts using 'weight'
fig.update_layout(
    title=dict(
        text="User Migration Rates of Incentivized Protocol in DEX Sector",  # Title
        font=dict(size=28, family='Arial', color='black', weight='bold'),
        x=0.5  # Center the title
    ),
    polar=dict(
        radialaxis=dict(
            visible=True,  # Show radial axis
            range=[0, 50],  # Set the range for the radial axis
            tickfont=dict(size=20, family='Arial', weight='bold'),  # Font size and bold for the radial ticks
            title=dict(text='User Migration Rate', font=dict(size=22, weight='bold'))  # Radial axis title
        ),

        
        angularaxis=dict(
            tickfont=dict(size=24, family='Arial', weight='bold')  # Font size and bold for the angular axis (protocol names)
        )
    ),
    showlegend=False  # Disable the legend
)

# Add footnote text
fig.add_annotation(
    text="User Migration Rate of Non-incentivized protocol to Incentivized protocol for DEX",
    showarrow=False,
    
    xref="paper", yref="paper",
    x=0.5, y=-0.15,
    font=dict(size=18, weight='bold'),
    xanchor='center', yanchor='top'
)

# Save the graph as an HTML file
fig.write_html("index.html")

# Display the radar chart
# fig.show()
