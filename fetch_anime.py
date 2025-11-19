import requests
import json

# Endpoint API
url = "https://api.jikan.moe/v4/top/anime?type=movie"

# Mengambil data dari API
response = requests.get(url)

# Memeriksa apakah request berhasil
if response.status_code == 200:
    data = response.json()
    
    # Menyimpan data ke file JSON
    with open('anime_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("Data berhasil diambil dan disimpan ke anime_data.json")
    print(f"Total anime: {len(data.get('data', []))}")
else:
    print(f"Error: {response.status_code}")
