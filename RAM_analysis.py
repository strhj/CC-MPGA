import pandas as pd
import numpy as np
import re


def process_excel_data(input_file, output_file):
    # Read the Excel file
    # Requires openpyxl installation: pip install openpyxl
    df = pd.read_excel(input_file)

    # Define the column names to be calculated
    target_cols = ['RV11', 'RV12', 'RV20', 'RV30', 'RV40', 'RV50']

    def parse_cell(cell):
        """Parse cells in '123.45±6.78' format"""
        if pd.isna(cell) or str(cell).strip() == '':
            return 0.0, 0.0
        # Use regex to match numbers (including decimals and signs)
        numbers = re.findall(r"[-+]?\d*\.\d+|\d+", str(cell))
        if len(numbers) >= 2:
            return float(numbers[0]), float(numbers[1])
        return 0.0, 0.0

    all_column_results = []

    # Iterate through each row for calculation
    for index, row in df.iterrows():
        row_means = []
        row_vars = []  # To store variances

        for col in target_cols:
            mean, sd = parse_cell(row[col])
            row_means.append(mean)
            row_vars.append(sd ** 2)  # Variance = Standard Deviation squared

        # Calculate combined Mean (sum)
        total_mean = sum(row_means)
        # Calculate combined SD (Square root of the sum of variances - Law of Error Propagation)
        total_sd = np.sqrt(sum(row_vars))

        # Store in list, keep two decimal places and format the string
        all_column_results.append(f"{total_mean:.2f}±{total_sd:.2f}")

    # Write calculation results into a new column 'All'
    df['All'] = all_column_results

    # Export to a new Excel file
    df.to_excel(output_file, index=False, engine='openpyxl')

if __name__ == "__main__":
    process_excel_data('RAMraw.xlsx', 'RAM_analysis.xlsx')