from bs4 import BeautifulSoup
import os
import pandas as pd

d = {'title': [], 'price': [], 'link': []}

# Base URL to complete the relative links scraped from Amazon
BASE_URL = "https://www.amazon.in"

# Loop through all files in the data folder
for file in os.listdir("data"):
    with open(f"data/{file}", encoding="utf-8") as f:
        html_doc = f.read()
        
    soup = BeautifulSoup(html_doc, 'html.parser')
    
    # Find the title header
    t = soup.find("h2")
    
    if t:
        # Get the product title text cleanly
        title = t.get_text().strip()
        
        # FIX: Find the 'a' tag wrapping the 'h2' from the outside
        L = t.find_parent("a")
        if L and 'href' in L.attrs:
            # Join the base URL with the scraped relative link
            link = BASE_URL + L['href']
        else:
            link = "No Link Found"
            
        # Extract the Price safely
        p = soup.find("span", class_="a-price-whole")
        price = p.get_text().strip() if p else "No Price Found"
        
        # Append the scraped data to the dictionary
        d['title'].append(title)
        d['price'].append(price)    
        d['link'].append(link)
    else:
        print(f"No h2 tag found in {file}")

# Create a DataFrame from the collected data
df = pd.DataFrame(data=d)
# Save the DataFrame to a CSV file
df.to_csv("data.csv", index=False)