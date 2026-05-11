import pandas as pd
import os

# File to append (Change this each time you run the script)
input_file = 'wombat-exchange_tvl_data.csv'  # Change to your specific file name

# Protocol and Type values (Change these as needed for each run)
protocol_value = "Wombat Exchange"  # Change as needed
type_value = "Non-incentive"  # Change as needed

# Output file where all data will be appended
output_file = 'TVL_data.csv'

# Check if the output file already exists
if os.path.exists(output_file):
    # Load existing data from the output file
    all_data = pd.read_csv(output_file)
else:
    # Start with an empty dataframe if file does not exist
    all_data = pd.DataFrame()

# Read the current input file
df = pd.read_csv(input_file)

# Add the 'protocol' and 'type' columns
df['protocol'] = protocol_value
df['type'] = type_value

# Append the new data to the existing dataframe
all_data = pd.concat([all_data, df], ignore_index=True)

# Save the updated data back to the output CSV file (appending the new data)
all_data.to_csv(output_file, index=False)

print(f"Data from {input_file} successfully appended to {output_file}")
