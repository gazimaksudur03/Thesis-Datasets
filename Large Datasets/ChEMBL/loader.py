from chembl_webresource_client.new_client import new_client
import pandas as pd

print("Fetching DTI data from ChEMBL API...")

activity = new_client.activity

print("Downloading activities... (this may take a few minutes)")
results = activity.filter(
    pchembl_value__isnull=False,
    standard_type__in=['IC50', 'Ki', 'Kd', 'EC50']
)[:100000]

df = pd.DataFrame(results)
print(f"\nDownloaded {len(df)} activity records")
print(f"Columns: {list(df.columns)}")
print(df.head())

df.to_csv('chembl_dti_activities.csv', index=False)
print("\nSaved to chembl_dti_activities.csv")
print(f"Unique compounds: {df['molecule_chembl_id'].nunique()}")
print(f"Unique targets: {df['target_chembl_id'].nunique()}")