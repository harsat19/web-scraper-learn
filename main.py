import json
import os
from scraper import scraper
 
if __name__ == '__main__':
    # Define the URL
    url = 'https://www.dicoding.com/academies/list'
 
    data = scraper(url)
 
    # Save data to JSON file
    os.makedirs('output', exist_ok=True)
    
    with open('output/dicoding_data.json', 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4, ensure_ascii=False)