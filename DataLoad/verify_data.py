import pandas as pd
import os

# Set correct path (same folder as loader.py)
data_dir = 'D:/Thesis/Datasets/DataLoad/data'

# Check if path exists
if not os.path.exists(data_dir):
    print(f"Path not found: {data_dir}")
    print("Searching for data files...")
    for root, dirs, files in os.walk('D:/Thesis/Datasets'):
        for f in files:
            if f == 'train.csv':
                print(f"  Found: {os.path.join(root, f)}")
    exit()

# Load
davis_train = pd.read_csv(f'{data_dir}/davis/train.csv')
kiba_train = pd.read_csv(f'{data_dir}/kiba/train.csv')

print("=" * 60)
print("DAVIS DATASET")
print("=" * 60)
print(f"Shape          : {davis_train.shape}")
print(f"Columns        : {list(davis_train.columns)}")
print(f"Unique Drugs   : {davis_train['Drug_ID'].nunique()}")
print(f"Unique Targets : {davis_train['Target_ID'].nunique()}")
print(f"Affinity (Y)   : min={davis_train['Y'].min():.2f}, max={davis_train['Y'].max():.2f}, mean={davis_train['Y'].mean():.2f}")
print(f"\nSample SMILES  : {davis_train['Drug'].iloc[0][:80]}...")
print(f"Sample Sequence: {davis_train['Target'].iloc[0][:80]}...")

print("\n" + "=" * 60)
print("KIBA DATASET")
print("=" * 60)
print(f"Shape          : {kiba_train.shape}")
print(f"Columns        : {list(kiba_train.columns)}")
print(f"Unique Drugs   : {kiba_train['Drug_ID'].nunique()}")
print(f"Unique Targets : {kiba_train['Target_ID'].nunique()}")
print(f"Affinity (Y)   : min={kiba_train['Y'].min():.2f}, max={kiba_train['Y'].max():.2f}, mean={kiba_train['Y'].mean():.2f}")

print("\n" + "=" * 60)
print("READY FOR DTI RESEARCH ✓")
print("=" * 60)