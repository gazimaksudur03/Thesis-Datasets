# Good Question! Let's Clarify

## What You Downloaded vs Original Full Data

| Feature | Original Davis Paper | Your Download (DeepDTA) |
|---------|---------------------|------------------------|
| **Drugs** | 72 kinase inhibitors | 68 |
| **Targets** | 442 kinases | 442 |
| **Total** | 31,824 (72×442) | 30,056 (68×442) |
| **Missing** | - | 4 drugs removed (invalid SMILES) |

| Feature | Original KIBA Paper | Your Download (DeepDTA) |
|---------|---------------------|------------------------|
| **Drugs** | 2,116 compounds | 2,111 |
| **Targets** | 229 kinases | 229 |
| **Total** | ~246,088 known | 118,254 (NaN removed) |
| **Missing** | - | 5 drugs removed + NaN entries filtered |

---

## What's Different?

### 1. Slight Filtering by DeepDTA Authors
```
Original Davis  → 72 drugs
DeepDTA version → 68 drugs (4 removed due to invalid SMILES)

Original KIBA   → 2,116 drugs  
DeepDTA version → 2,111 drugs (5 removed)
```

### 2. KIBA Has Many Missing Values (NaN)
```
Full KIBA matrix: 2,111 × 229 = 483,419 possible pairs
Known values   : 118,254 (~24.5%)
Unknown (NaN)  : 365,165 (~75.5%)  ← Removed in your download
```

### 3. Cross-Validation Folds (You Didn't Download Yet)
```
DeepDTA provides 5 predefined train/test folds
These are STANDARD folds used by most DTI papers
Your current split is random 80/10/10
```

---

## ⚠️ Important: Download the Standard Folds

Most DTI papers use **DeepDTA's 5-fold cross-validation splits**, not random splits. Let's download those too:

```python
# save as download_folds.py

import os
import json
import requests

base_url = "https://raw.githubusercontent.com/hkmztrk/DeepDTA/master/data"

for dataset in ['davis', 'kiba']:
    os.makedirs(f'./data/{dataset}/folds', exist_ok=True)
    
    print(f"\nDownloading {dataset.upper()} folds...")
    
    for fold in range(5):
        # Train folds
        url = f"{base_url}/{dataset}/folds/train_fold_setting1.txt"
        if fold == 0:
            response = requests.get(url)
            if response.status_code == 200:
                with open(f'./data/{dataset}/folds/train_fold_setting1.txt', 'wb') as f:
                    f.write(response.content)
                print(f"  Saved train folds ✓")
        
        # Test fold
        url = f"{base_url}/{dataset}/folds/test_fold_setting1.txt"
        if fold == 0:
            response = requests.get(url)
            if response.status_code == 200:
                with open(f'./data/{dataset}/folds/test_fold_setting1.txt', 'wb') as f:
                    f.write(response.content)
                print(f"  Saved test fold ✓")

# Verify
for dataset in ['davis', 'kiba']:
    fold_path = f'./data/{dataset}/folds/train_fold_setting1.txt'
    if os.path.exists(fold_path):
        with open(fold_path, 'r') as f:
            content = f.read()
            folds = json.loads(content)
            print(f"\n{dataset.upper()} Folds:")
            for i, fold in enumerate(folds):
                print(f"  Fold {i}: {len(fold)} training indices")

print("\nFolds downloaded ✓")
```

```bash
python download_folds.py
```

---

## Complete Data Sources Comparison

```
Source              Davis    KIBA     Folds    Used In Papers
──────────────────────────────────────────────────────────────
DeepDTA GitHub ✅   68/442   2111/229  Yes     Most cited
  (What you have)

TDC (Harvard)      Same     Same      Yes     Growing usage
  (Had build error)

Original Paper     72/442   2116/229  No      Reference only

BindingDB          Larger   Larger    No      Custom research
```

---

## Are You Missing Anything Important?

| Item | Status | Impact |
|------|--------|--------|
| Drug SMILES | ✅ Complete | - |
| Protein Sequences | ✅ Complete | - |
| Affinity Values | ✅ Complete | - |
| Standard Folds | ⚠️ Need to download | **Critical for fair comparison** |
| Train/Valid/Test | ✅ Have (random split) | OK for initial experiments |

---

## Bottom Line

> **YES** — you have essentially the **complete benchmark datasets** used in DTI research. The minor differences (4 drugs in Davis, 5 in KIBA) are standard preprocessing that **ALL papers use**.
>
> **One thing to add**: Download the **standard 5-fold splits** if you want to compare your results with published papers fairly.

Would you like to download the folds and set up proper cross-validation?