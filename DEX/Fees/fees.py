import requests
import csv
from datetime import datetime

def fetch_protocol_data(protocol_name):
    url = f"https://api.llama.fi/summary/fees/{protocol_name}?dataType=dailyRevenue"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed to fetch data for {protocol_name}")
        return None

def save_to_csv(data, protocol_name):
    file_name = f"{protocol_name}.csv"
    headers = ['Date']
    revenue_by_date = {}

    start_date = datetime(2023, 6, 1)
    end_date = datetime(2024, 8, 31)

    for entry in data['totalDataChartBreakdown']:
        date = datetime.utcfromtimestamp(entry[0]).strftime('%Y-%m-%d')
        date_obj = datetime.strptime(date, '%Y-%m-%d')

        if start_date <= date_obj <= end_date:
            arbitrum_data = entry[1].get('arbitrum', {})

            if date not in revenue_by_date:
                revenue_by_date[date] = {}

            for version, revenue in arbitrum_data.items():
                if version not in headers:
                    headers.append(version)
                revenue_by_date[date][version] = revenue

    # Writing the data to CSV
    with open(file_name, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        for date, revenues in revenue_by_date.items():
            row = [date]
            for version in headers[1:]:
                row.append(revenues.get(version, 0))
            writer.writerow(row)
    
    print(f"Data saved to {file_name}")

def main():
    protocol_name = "chronos"  # Set the protocol name here
    data = fetch_protocol_data(protocol_name)
    if data:
        save_to_csv(data, protocol_name)

if __name__ == "__main__":
    main()
