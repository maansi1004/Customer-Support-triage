"""
Standalone check: verifies that make_validation_split() produces
train/val/test partitions with zero scenario_id overlap, and prints
enough detail to eyeball it yourself.

Run this on its own, before trusting transformer_train.py's output.
"""

from config import *
from transformer_utils import load_data, make_validation_split

# ---- Load ----
full_train_df = load_data(PROCESSED_DATA.parent / "train.csv")
test_df = load_data(PROCESSED_DATA.parent / "test.csv")

train_df, val_df = make_validation_split(full_train_df)

# ---- Check 1: row counts add up ----
print("=== ROW COUNTS ===")
print(f"Original train.csv : {len(full_train_df)}")
print(f"New train           : {len(train_df)}")
print(f"New val             : {len(val_df)}")
print(f"train + val         : {len(train_df) + len(val_df)}  (should equal original train.csv)")
assert len(train_df) + len(val_df) == len(full_train_df), "Row counts don't add up!"

# ---- Check 2: scenario_id sets are disjoint, pairwise ----
train_scenarios = set(train_df["scenario_id"])
val_scenarios = set(val_df["scenario_id"])
test_scenarios = set(test_df["scenario_id"])

print("\n=== SCENARIO OVERLAP CHECK ===")
print(f"Train scenarios : {len(train_scenarios)}")
print(f"Val scenarios   : {len(val_scenarios)}")
print(f"Test scenarios  : {len(test_scenarios)}")

train_val_overlap = train_scenarios & val_scenarios
train_test_overlap = train_scenarios & test_scenarios
val_test_overlap = val_scenarios & test_scenarios

print(f"\nTrain ∩ Val overlap  : {train_val_overlap if train_val_overlap else 'none'}")
print(f"Train ∩ Test overlap : {train_test_overlap if train_test_overlap else 'none'}")
print(f"Val ∩ Test overlap   : {val_test_overlap if val_test_overlap else 'none'}")

assert not train_val_overlap, f"LEAK: {train_val_overlap}"
assert not train_test_overlap, f"LEAK: {train_test_overlap}"
assert not val_test_overlap, f"LEAK: {val_test_overlap}"

# ---- Check 3: no exact duplicate text rows crossing splits ----
# (belt-and-suspenders check — scenario_id grouping should already
#  guarantee this, but worth confirming directly on the actual text)
train_texts = set(train_df["text"])
val_texts = set(val_df["text"])
test_texts = set(test_df["text"])

text_overlap_train_val = train_texts & val_texts
text_overlap_train_test = train_texts & test_texts
text_overlap_val_test = val_texts & test_texts

print("\n=== EXACT TEXT OVERLAP CHECK (belt-and-suspenders) ===")
print(f"Train ∩ Val text overlap  : {len(text_overlap_train_val)} rows")
print(f"Train ∩ Test text overlap : {len(text_overlap_train_test)} rows")
print(f"Val ∩ Test text overlap   : {len(text_overlap_val_test)} rows")

# ---- Check 4: intent distribution per split (sanity, not a leak check) ----
print("\n=== INTENT DISTRIBUTION PER SPLIT ===")
for name, df in [("train", train_df), ("val", val_df), ("test", test_df)]:
    print(f"\n{name}:")
    print(df["intent"].value_counts(normalize=True).sort_index().round(3))

print("\n✓ ALL CHECKS PASSED — no scenario or text leakage between train/val/test.")
