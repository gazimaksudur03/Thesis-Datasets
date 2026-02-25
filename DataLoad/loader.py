import os
import json
import pickle
import requests
import zipfile
import pandas as pd
import numpy as np

# ===== CREATE FOLDERS =====
os.makedirs('./data/davis', exist_ok=True)
os.makedirs('./data/kiba', exist_ok=True)
os.makedirs('./data/raw', exist_ok=True)

# ===== DOWNLOAD DeepDTA DATA =====
base_url = "https://raw.githubusercontent.com/hkmztrk/DeepDTA/master/data"

files_to_download = {
    "davis": ["ligands_iso.txt", "proteins.txt", "Y"],
    "kiba": ["ligands_iso.txt", "proteins.txt", "Y"]
}

for dataset, files in files_to_download.items():
    print(f"\n{'='*50}")
    print(f"Downloading {dataset.upper()} dataset...")
    print('='*50)
    
    for fname in files:
        url = f"{base_url}/{dataset}/{fname}"
        save_path = f"./data/raw/{dataset}_{fname}"
        
        print(f"  Downloading {fname}...")
        response = requests.get(url)
        
        if response.status_code == 200:
            mode = 'wb' if fname == 'Y' else 'w'
            encoding = None if fname == 'Y' else 'utf-8'
            
            with open(save_path, 'wb') as f:
                f.write(response.content)
            print(f"  Saved: {save_path} ✓")
        else:
            print(f"  Failed: {url} (Status: {response.status_code})")

# ===== PROCESS DAVIS =====
print(f"\n{'='*50}")
print("Processing DAVIS...")
print('='*50)

with open('./data/raw/davis_ligands_iso.txt', 'r') as f:
    davis_drugs = json.load(f)

with open('./data/raw/davis_proteins.txt', 'r') as f:
    davis_proteins = json.load(f)

Y_davis = pickle.load(
    open('./data/raw/davis_Y', 'rb'), 
    encoding='latin1'
)
Y_davis = np.array(Y_davis)

print(f"  Drugs    : {len(davis_drugs)}")
print(f"  Proteins : {len(davis_proteins)}")
print(f"  Affinity : {Y_davis.shape}")

# Convert to TSV-like format (Drug, Target, Affinity)
rows = []
drug_names = list(davis_drugs.keys())
protein_names = list(davis_proteins.keys())

for i, drug_name in enumerate(drug_names):
    for j, protein_name in enumerate(protein_names):
        rows.append({
            'Drug_ID': drug_name,
            'Drug': davis_drugs[drug_name],           # SMILES
            'Target_ID': protein_name,
            'Target': davis_proteins[protein_name],    # Sequence
            'Y': Y_davis[i][j]                         # Kd value
        })

davis_df = pd.DataFrame(rows)

# Train/Valid/Test split (80/10/10)
np.random.seed(42)
n = len(davis_df)
indices = np.random.permutation(n)
train_end = int(0.8 * n)
valid_end = int(0.9 * n)

davis_train = davis_df.iloc[indices[:train_end]]
davis_valid = davis_df.iloc[indices[train_end:valid_end]]
davis_test = davis_df.iloc[indices[valid_end:]]

davis_df.to_csv('./data/davis/full_dataset.csv', index=False)
davis_train.to_csv('./data/davis/train.csv', index=False)
davis_valid.to_csv('./data/davis/valid.csv', index=False)
davis_test.to_csv('./data/davis/test.csv', index=False)

print(f"  Full dataset : {len(davis_df)} rows")
print(f"  Train        : {len(davis_train)} rows")
print(f"  Valid        : {len(davis_valid)} rows")
print(f"  Test         : {len(davis_test)} rows")
print(f"  Saved to ./data/davis/ ✓")

# ===== PROCESS KIBA =====
print(f"\n{'='*50}")
print("Processing KIBA...")
print('='*50)

with open('./data/raw/kiba_ligands_iso.txt', 'r') as f:
    kiba_drugs = json.load(f)

with open('./data/raw/kiba_proteins.txt', 'r') as f:
    kiba_proteins = json.load(f)

Y_kiba = pickle.load(
    open('./data/raw/kiba_Y', 'rb'), 
    encoding='latin1'
)
Y_kiba = np.array(Y_kiba)

print(f"  Drugs    : {len(kiba_drugs)}")
print(f"  Proteins : {len(kiba_proteins)}")
print(f"  Affinity : {Y_kiba.shape}")

# Convert to TSV-like format
rows = []
drug_names = list(kiba_drugs.keys())
protein_names = list(kiba_proteins.keys())

for i, drug_name in enumerate(drug_names):
    for j, protein_name in enumerate(protein_names):
        value = Y_kiba[i][j]
        if not np.isnan(value):  # KIBA has NaN for missing
            rows.append({
                'Drug_ID': drug_name,
                'Drug': kiba_drugs[drug_name],
                'Target_ID': protein_name,
                'Target': kiba_proteins[protein_name],
                'Y': value
            })

kiba_df = pd.DataFrame(rows)

# Train/Valid/Test split (80/10/10)
n = len(kiba_df)
indices = np.random.permutation(n)
train_end = int(0.8 * n)
valid_end = int(0.9 * n)

kiba_train = kiba_df.iloc[indices[:train_end]]
kiba_valid = kiba_df.iloc[indices[train_end:valid_end]]
kiba_test = kiba_df.iloc[indices[valid_end:]]

kiba_df.to_csv('./data/kiba/full_dataset.csv', index=False)
kiba_train.to_csv('./data/kiba/train.csv', index=False)
kiba_valid.to_csv('./data/kiba/valid.csv', index=False)
kiba_test.to_csv('./data/kiba/test.csv', index=False)

print(f"  Full dataset : {len(kiba_df)} rows")
print(f"  Train        : {len(kiba_train)} rows")
print(f"  Valid        : {len(kiba_valid)} rows")
print(f"  Test         : {len(kiba_test)} rows")
print(f"  Saved to ./data/kiba/ ✓")

# ===== SUMMARY =====
print(f"\n{'='*50}")
print("DOWNLOAD COMPLETE ✓")
print('='*50)
print(f"\nDavis columns: {list(davis_df.columns)}")
print(f"KIBA columns : {list(kiba_df.columns)}")
print(f"\nSample Davis row:")
print(davis_df.iloc[0])
print(f"\nSample KIBA row:")
print(kiba_df.iloc[0])
print(f"\nFiles saved in:")
for root, dirs, files in os.walk('./data'):
    for file in files:
        if file.endswith('.csv'):
            path = os.path.join(root, file)
            size = os.path.getsize(path) / (1024*1024)
            print(f"  {path} ({size:.2f} MB)")