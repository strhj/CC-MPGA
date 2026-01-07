import os
import re
import matplotlib.pyplot as plt
import numpy as np

def extract_numbers(input_string):
    pattern = re.compile(r"[\d.]+")

    match = pattern.search(input_string)

    if match:
        # group(0) return string
        number_str = match.group(0)
        try:
            return int(number_str)
        except ValueError:
            print(f"Warning: Could not convert '{number_str}' to a number.")
            return None
    else:
        return None

def process_msf_files(root_folder):
    """
    Reads .msf files in a folder and its subfolders, extracts a specific number,
    and calculates list based on that number.

    Args:
        root_folder (str): The path to the root folder to search.

    Returns:
       - A: The list of numbers extracted from the files.
    """
    list_a = []

    # Walk through the directory and its subdirectories
    for dirpath, _, filenames in os.walk(root_folder):
        for filename in filenames:
            # Check if the file has a .msf extension
            if filename.endswith(".msf") and not filename.startswith("BBS"):
                file_path = os.path.join(dirpath, filename)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        # Read all lines from the file
                        lines = f.readlines()
                        # Check if the file has at least 5 lines
                        if len(lines) >= 5:
                            fifth_line = lines[4]  # Index 4 is the fifth line
                            # Check if the fifth line contains the specific string
                            if "MSF:  " in fifth_line:
                                # Extract the number after "MSF:  "
                                number_str = fifth_line.split("MSF:  ")[1].strip()
                                try:
                                    number = extract_numbers(number_str)
                                    list_a.append(number)
                                except ValueError:
                                    print(f"Warning: Could not convert '{number_str}' to a number in file: {file_path}")
                except Exception as e:
                    print(f"Error reading file {file_path}: {e}")

    return list_a

if __name__ == '__main__':
    # Set the global font to Times New Roman
    plt.rcParams['font.family'] = 'serif'
    plt.rcParams['font.serif'] = ['Times New Roman'] + plt.rcParams['font.serif']
    plt.rcParams['mathtext.fontset'] = 'stix'
    plt.rcParams['font.size'] = 14

    folder_path = './origindata/bb3_release'
    # Assuming process_msf_files is a function that returns the lists.
    # For demonstration purposes, I will create some dummy data.
    list_a = process_msf_files(folder_path)

    list_b = []
    list_c = []

    with open('Interger_coding.txt', 'r', encoding='utf-8') as f_b:
        for line in f_b:
            if line.strip():  # 确保不是空行
                list_b.append(float(line.strip()))

    with open('Binary_coding.txt', 'r', encoding='utf-8') as f_c:
        for line in f_c:
            if line.strip():
                list_c.append(float(line.strip()))

    print("List A (Extracted):", list_a)
    print("List B (From File):", list_b)
    print("List C (From File):", list_c)

    A = np.array(list_a)
    B = np.array(list_b)
    C = np.array(list_c)

    # Create the plot
    plt.style.use('seaborn-whitegrid')
    fig, ax = plt.subplots(figsize=(10, 6))

    # Plot the lines
    line1, = ax.plot(A, B, color='#4CAF50', linewidth=2.5, marker='o', markersize=8, label='Integer Encoding')
    line2, = ax.plot(A, C, color='#2196F3', linewidth=2.5, marker='s', markersize=8, label='Binary Encoding')

    # Add titles and labels
    ax.set_xlabel('Sequence length', fontsize=14, fontname='Times New Roman', labelpad=15)
    ax.set_ylabel('Peak RAM (MB)', fontsize=14, fontname='Times New Roman', labelpad=15)

    # Customize the ticks and grid
    # Set the font for tick labels
    ax.tick_params(axis='both', which='major', labelsize=12)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontname('Times New Roman')

    ax.grid(True, linestyle='--', alpha=0.6)

    # Add a legend
    # Set the font for the legend text
    ax.legend(fontsize=12, frameon=True, shadow=True, fancybox=True)
    for text in ax.legend().get_texts():
        text.set_fontname('Times New Roman')

    # Use tight_layout to ensure everything fits
    plt.tight_layout()

    # Save the figure as a high-resolution JPG file
    plt.savefig('memory_analysis.jpg', dpi=300)

    # Show the plot
    plt.show()
