import pandas as pd
import numpy as np
import ast
import re

def convert_seconds_to_hms(seconds):
    """
    convert the time string
    """
    if not isinstance(seconds, (int, float)):
        return "0s"

    seconds = int(round(seconds))
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    remaining_seconds = seconds % 60

    hms_str = ""
    if hours > 0:
        hms_str += f"{hours}h"
    if minutes > 0:
        hms_str += f"{minutes}m"
    if remaining_seconds > 0 or (hours == 0 and minutes == 0):
        hms_str += f"{remaining_seconds}s"

    return hms_str if hms_str else "0s"


def hms_to_seconds(hms_str):
    """
    Converts a time string like '1h20m30s' into total seconds.
    Supported formats: '1h20m', '30m10s', '45s', '2h', etc.
    """
    if not isinstance(hms_str, str) or hms_str.strip() == "":
        return 0

    # Use regular expressions to find digits preceding h, m, and s
    hours = re.search(r'(\d+)h', hms_str)
    minutes = re.search(r'(\d+)m', hms_str)
    seconds = re.search(r'(\d+)s', hms_str)

    total_seconds = 0
    if hours:
        total_seconds += int(hours.group(1)) * 3600
    if minutes:
        total_seconds += int(minutes.group(1)) * 60
    if seconds:
        total_seconds += int(seconds.group(1))

    return total_seconds


def process_time_data(input_file, output_file):
    """
    Reads an Excel and calculates the Mean and Variance for each cell and saves to a new file.
    """
    try:
        # Read the Excel file
        # The first row is automatically treated as the header (Datasets)
        df = pd.read_excel(input_file, engine='openpyxl')

        # Create a copy of the dataframe to store results
        result_df = df.copy()

        # Iterate through rows (Algorithms)
        for row_idx in range(len(df)):
            # Iterate through columns starting from index 1 (skipping Algorithm names)
            for col_idx in range(1, len(df.columns)):
                cell_value = df.iloc[row_idx, col_idx]

                try:
                    if isinstance(cell_value, str):
                        data_list = ast.literal_eval(cell_value)
                    else:
                        data_list = cell_value

                    # Convert each HMS string in the list to numerical seconds
                    seconds_list = [hms_to_seconds(t) for t in data_list]

                    if seconds_list and len(seconds_list) > 0:
                        mean_val = np.mean(seconds_list)
                        var_val = np.var(seconds_list)

                        # Format the output as "Mean (Variance)"
                        # result_str = f"{mean_val:.2f} ({var_val:.2f})"

                        # Alternative: Convert mean back to HMS for readability
                        result_str = f"{mean_val:.2f} ({var_val:.2f})"
                    else:
                        result_str = "0.00 (0.00)"

                except Exception as e:
                    # Log error for specific cell if parsing fails
                    print(f"Error processing Row {row_idx}, Column {col_idx}: {e}")
                    result_str = "N/A"

                # Write the calculated string back to the result dataframe
                result_df.iloc[row_idx, col_idx] = result_str

        # Save the processed data to a new Excel file
        result_df.to_excel(output_file, index=False, engine='openpyxl')
        print(f"Success: Processed data saved to '{output_file}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Configuration
    input_xlsx = 'time_input.xlsx'
    output_xlsx = 'time_results.xlsx'

    # Run the processing function
    process_time_data(input_xlsx, output_xlsx)