import pandas as pd
import matplotlib.pyplot as plt
import glob
import os
import numpy as np
import re

# ==============================================================
# 1. FILE PATH & SELECTION
# ==============================================================
data_path = "./data"
files = glob.glob(os.path.join(data_path, "*.txt"))

# --- CUSTOM SORTING LOGIC ---
def sort_key(filepath):
    filename = os.path.basename(filepath).lower()
    if 'prestine' in filename or 'pristine' in filename:
        return 0.0  # Put pristine first
    # Extract the number (e.g., 8.5 from "8.5nj.txt")
    numbers = re.findall(r"[-+]?\d*\.\d+|\d+", filename)
    return float(numbers[0]) if numbers else 999.0

files.sort(key=sort_key) # This reorders the files 8.5, 9, 9.5... 14

# ==============================================================
# 2. STYLE CUSTOMIZATION
# ==============================================================
LINE_WIDTH = 1.2
NORMALIZE = True  

def draw_raman_comparison():
    if not files:
        print(f"No .txt files found in: {data_path}")
        return

    plt.figure(figsize=(10, 6), dpi=150)
    
    num_files = len(files)
    # Using 'turbo' or 'plasma' for a clear progression of energy levels
    colors = plt.cm.turbo(np.linspace(0, 1, num_files)) 

    for i, file in enumerate(files):
        try:
            df = pd.read_csv(file, sep=None, engine='python', header=None)
            x = df.iloc[:, 0]
            y = df.iloc[:, 1]
            
            if NORMALIZE:
                y = (y - y.min()) / (y.max() - y.min())
            
            label_name = os.path.basename(file).replace('.txt', '')
            
            plt.plot(x, y, 
                     label=label_name, 
                     color=colors[i], 
                     linewidth=LINE_WIDTH,
                     alpha=0.8) # Slight transparency helps see overlapping peaks
                     
        except Exception as e:
            print(f"Skipping {file} due to error: {e}")

    # ==============================================================
    # 3. GRAPH AESTHETICS
    # ==============================================================
    plt.xlabel(r'Raman Shift ($cm^{-1}$)', fontsize=13)
    plt.ylabel('Normalized Intensity (a.u.)', fontsize=13)
    plt.title('Raman Spectra: Pristine vs. 8.5nJ - 14nJ,dots_Spacing = 800 nm', fontsize=15, pad=15)
    
    plt.tick_params(direction='in', top=True, right=True, labelsize=11)
    plt.legend(frameon=False, fontsize=9, loc='center left', bbox_to_anchor=(1, 0.5))
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    draw_raman_comparison()
