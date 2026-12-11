"""This code is used to map diseases to icd code"""
import pandas as pd
import json
import sys
import ast
import requests
import os
from dotenv import load_dotenv
from pathlib import Path


sys.path.append("/Users/iaranase/Documents/Work/PrivateGit/SkinCaptioning/CostAwareTraining/Utils")
from utils import obtain_information,load_name_expansions,expand_labels

ROOT = Path(__file__).resolve().parents[2]

DATASET = "SCIN" # "SCIN" OR DermDDX

TOKEN_ENDPOINT = 'https://icdaccessmanagement.who.int/connect/token'
CLIENT_ID = os.environ.get("ICD_CLIENTID")
CLIENT_SECRET = os.environ.get("ICD_CLIENTSECRET")
SCOPE = 'icdapi_access'
GRANT_TYPE = 'client_credentials'
SEARCH_URI = 'https://id.who.int/icd/release/11/2026-01/mms/search'


def get_icd_headers():
    """Authenticate against the WHO ICD API and return headers for subsequent requests."""
    payload = {'client_id': CLIENT_ID,
               'client_secret': CLIENT_SECRET,
               'scope': SCOPE,
               'grant_type': GRANT_TYPE}

    r = requests.post(TOKEN_ENDPOINT, data=payload, verify=False).json()
    token = r['access_token']

    return {'Authorization': 'Bearer ' + token,
            'Accept': 'application/json',
            'Accept-Language': 'en',
            'API-Version': 'v2'}


def search_icd_code(disease_name, headers, search_uri=SEARCH_URI):
    """Query the ICD API for a single disease name, returning [title, score, code] matches."""
    r = requests.get(search_uri, headers=headers, params={'q': disease_name}, verify=False)
    results = r.json()

    matches = []
    for entity in results.get('destinationEntities', []):
        title = entity['title'].replace('<em class="found">', '').replace('</em>', '')
        matches.append([title, entity.get('score'), entity.get('theCode', '(no code)')])

    return matches


def map_diseases_to_icd(diseases, output_path):
    """Look up ICD codes for a list of disease names and save the results as JSON."""
    headers = get_icd_headers()

    disease_to_icd = {}
    for name in diseases:
        print(f"Parsing the disease {name}")
        disease_to_icd[name] = search_icd_code(name, headers)

    with open(output_path, "w") as fp:
        json.dump(disease_to_icd, fp)

    return disease_to_icd


print(f"Root of directory : {ROOT}")

# Differentials from the Book
# json_path = os.path.join(ROOT,"Data/JacksonDermatology/diagnosis_entries.json")
# differentials, differential_group = obtain_information(json_path)
# map_diseases_to_icd(list(differential_group.keys()), os.path.join(ROOT,"Data/JacksonDermatology/icd_11_jacksondifferentialdiseases.json"))
if DATASET =="SCIN":
    df_path = "Data/SCIN/scin_differentials.csv"
else:
    df_path = "Data/DermDDx/dermddx_differentials.csv"

pre_set = load_name_expansions()
print(pre_set)




