import pandas as pd
import plotly.graph_objects as go

# List of protocols and their corresponding CSV file names
protocols = [
    "gmx",
    "mux-protocol",
    "vertex",
    "apx-finance",
    "hmx",
    "vela-exchange"
]

# Initialize an empty figure
fig = go.Figure()

# Read each CSV file, calculate the 7-day moving average, and add traces to the figure
for protocol in protocols:
    # Load the CSV file
    df = pd.read_csv(f'{protocol}_tvl_data.csv')
    
  