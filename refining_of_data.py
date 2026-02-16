import pandas as pd
from Bio.Align import PairwiseAligner

# 1. THE REFERENCE: 1IVP Wild-Type HIV-2 Protease
REF_SEQ = "PQFSLWKRPVVTAYIEGQPVEVLLDTGADDSIVAGIELGNNYSPKIVGGIGGFINTLEYKNVEIEVLNKKVRATIMTGDTTPINIFGRNILTKGLGCTLNF"

# 2. DEFAULT ALIGNER (Uses standard scores)
aligner = PairwiseAligner()

# 3. LOAD DATA
input_file = "C:/Users/polin/Downloads/bio-2/LAB 1 - Copy/LAB 1 - Copy/HIV2_NCBI_Sequences.xlsx"
df = pd.read_excel(input_file)
print(f"Total sequences loaded: {len(df)}")

proper_sequences = []

# 4. LEVEL-WISE FILTERING LOOP
for index, row in df.iterrows():
    seq = str(row['Sequence']).upper().strip()
    
    # LEVEL 1: Length (90-110 AA)
    if not (90 <= len(seq) <= 110):
        continue

    # LEVEL 2: Functional Motif (DTG)
    if "DTG" not in seq:
        continue

    # LEVEL 3: BIOPYTHON GLOBAL ALIGNMENT (Default Values)
    # The default score is basically identity count if match=1, mismatch=0
    score = aligner.score(seq, REF_SEQ)
    identity_percent = (score / len(REF_SEQ)) * 100
    
    if identity_percent >= 80.0:
        row_dict = row.to_dict()
        row_dict['Identity_vs_1IVP'] = round(identity_percent, 2)
        proper_sequences.append(row_dict)

# 5. EXPORT
df_refined = pd.DataFrame(proper_sequences)
df_refined.to_excel("HIV2_PROPER_DATASET.xlsx", index=False)

print(f"Refinement complete. Final Count: {len(df_refined)}")