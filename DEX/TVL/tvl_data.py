import requests
import datetime
import csv
from datetime import timezone

# Function to fetch TVL data for a specific protocol and chain
def get_tvl_data(protocol, chain, start_date, end_date):
    url = f"https://api.llama.fi/protocol/{protocol}"
    response = requests.get(url)
    data = response.json()
    
    # Filter data by chain and date
    tvl_data = []
    if chain in data['chainTvls']:
        for record in data['chainTvls'][chain]['tvl']:
            record_date = datetime.datetime.fromtimestamp(record['date'], timezone.utc)
            if start_date <= record_date <= end_date:
                tvl_data.append({
                    'date': record_date,
                    'totalLiquidityUSD': float(record['totalLiquidityUSD'])
                })      
    else:
        print(f"No data found for chain: {chain}")
    
    return tvl_data

# Function to save simple TVL data to individual CSV files for each protocol
def save_tvl_data_to_csv(protocols, chain, start_date, end_date):
    for protocol in protocols:
        # Fetch TVL data
        tvl_data = get_tvl_data(protocol, chain, start_date, end_date)
        
        if not tvl_data:
            print(f"No data found for protocol: {protocol}")
            continue
        
        # Prepare data for CSV
        all_data = []
        for record in tvl_data:
            all_data.append({
                'date': record['date'].strftime('%Y-%m-%d'),
                'totalLiquidityUSD': record['totalLiquidityUSD']
            })
        
        # Save data to CSV for the specific protocol
        filename = f'{protocol}_tvl_data.csv'
        with open(filename, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=['date', 'totalLiquidityUSD'])
            writer.writeheader()
            writer.writerows(all_data)

        print(f'Saved data for protocol {protocol} to {filename}')

# Define parameters
protocols = [
    "curve-finance",
    "chronos",
    "camelot",
    "trader-joe",
    "ramses-exchange",
    "wombat-exchange"
]
chain = "Arbitrum"  # Chain name
start_date = datetime.datetime(2023,6, 1,  tzinfo=timezone.utc)
end_date = datetime.datetime(2024, 8, 31, tzinfo=timezone.utc)

# Save simple TVL data to individual CSV files for each protocol
save_tvl_data_to_csv(protocols, chain, start_date, end_date)
