import json
import json
from pathlib import Path

# Name extensions
# Some diseases in the dataset are abbreviated, so their full names are required for accurate mapping.
EXPANSIONS_PATH = Path(__file__).parent / "PreSets" / "disease_name_expansions.json"



# Expand abbreviated/slash labels in each case using pre_set_ (keeps order, drops duplicates)
def expand_labels(case,pre_set_):
    expanded = []
    for lbl in case:
        repl = pre_set_.get(lbl, lbl)
        expanded.extend([repl] if isinstance(repl, str) else repl)

    # Duplication is not required : Delete it [TBD]
    return list(dict.fromkeys(expanded))


def load_name_expansions(path=EXPANSIONS_PATH):
    """Flatten grouped expansions into {raw_label: [expanded names]}."""
    with open(path, encoding="utf-8") as f:
        groups = json.load(f)

    flat = {}
    for group, mapping in groups.items():
        for raw, names in mapping.items():
            if raw in flat:
                raise ValueError(f"Duplicate key '{raw}' in group '{group}'")
            flat[raw] = names
    return flat

def map_lower(array):
    """
    Convert each element in the array into lowercase
    
    """
    return [i.lower().strip() for i in array]


def obtain_information(json_path):
    """

    json_path : Path of JSON file for the Differential Diagnosi Book
    This function reads the json file and return
    unique differential diagnosis and diseaces (Each Diseace Include it's differentials)

    """

    with open(json_path, "r") as f:
        data = json.load(f)

    
    # Add all of unique differentials
    differentials = []

    # Each Diagnosis can have Differential Diagnosis per Diseace
    differential_group ={}

    for row in data:
        # Iterate each of disease + differentials,
        # differential_group.append({row["name"]:row["differentials"]})


        differential_group[row["name"].lower().strip()] = map_lower(row["differentials"])

        # Iterate though each diseases' differential
        for disease in row["differentials"]:
            # Append unique differentials

            differrential_name = disease.lower().strip()

            if differrential_name not in differentials:
                differentials.append(differrential_name)


    return differentials,differential_group


def unique_differentials(differential_group):

    """
    Find unique differential across diseases
    which are interesect between dataset labels
    and differential diagnosis book 
    
    """

    diffs = [] 
    for _,val in differential_group.items():

        for r in val:
            if r.lower() not in diffs:
                diffs.append(r.lower())
    return diffs,len(diffs)