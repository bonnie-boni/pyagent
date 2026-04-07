import requests
from bs4 import BeautifulSoup

def google_search(query):
    # Replace spaces with '+'
    query = query.replace(' ', '+')
    url = f"https://www.google.com/search?q={query}"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    results = []
    for g in soup.find_all('div', class_='tF2Cxc'):
        title = g.find('h3').text
        link = g.find('a')['href']
        snippet = g.find('span', class_='aCOpRe').text if g.find('span', class_='aCOpRe') else ''
        results.append((title, link, snippet))
    
    return results

query = input("Enter your search query: ")
results = google_search(query)

for i, (title, link, snippet) in enumerate(results, 1):
    print(f"{i}. {title}")
    print(f"   {link}")
    if snippet:
        print(f"   {snippet}\n")