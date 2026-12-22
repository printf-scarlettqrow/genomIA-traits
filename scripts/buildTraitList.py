# Arma config/traits.csv a partir de la lista curada de 77 rasgos del proyecto original.

import pandas as pd
import yaml

SOURCE_PATH = "/Users/izzi/Documents/genomIA-traits/config/traits.yaml"
OUTPUT_PATH = "config/traits.csv"

with open(SOURCE_PATH) as sourceFile:
    traits = yaml.safe_load(sourceFile)["traits"]

rows = []
for trait in traits:
    rows.append({
        "efo_id": trait["efo_id"],
        "label": trait["label"],
        "category": trait["category"],
        "match_ids": "|".join(trait["match_ids"]),
        "trait_patterns": "|".join(trait.get("catalog_trait_patterns", [])),
    })

traitList = pd.DataFrame(rows)
assert len(traitList) == 77, f"Se esperaban 77 rasgos y hay {len(traitList)}"
traitList.to_csv(OUTPUT_PATH, index=False)
print(f"{len(traitList)} rasgos escritos en {OUTPUT_PATH}")