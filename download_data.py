import requests
import os 
import zipfile  
URL = 'https://files.grouplens.org/datasets/movielens/ml-100k.zip'
DATA_DIR  = 'data'
zip_path = os.path.join(DATA_DIR,'ml-100k.zip')
os.makedirs(DATA_DIR, exist_ok=True)
response = requests.get(URL)
response.raise_for_status()
with open(zip_path, 'wb') as file:
    file.write(response.content)

with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(DATA_DIR)

os.remove(zip_path)