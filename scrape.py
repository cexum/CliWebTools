import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

userinput = None
while userinput != "exit":
    userinput = input(f'? ')
    # figure out a better way to handle this
    url = 'https://' + userinput
    # get the html
    try:
        html = requests.get(url, timeout=15).text
    except:
        #print(f'')
        continue

    # soup? ugh
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator='\n', strip=True) 

    # header 
    print(f'\n==========================================================')
    
    print(f'\nhtml')
    print(f'**********************************************************')
    print(f'{text[:2000]}') # what does the [:n] do again?    
    print(f'**********************************************************')
    
    print(f'\nlinks:') # links section
    print(f'**********************************************************')
    # copied from chatGPT...
    links = []
    for tag in soup.find_all('a'): # 'a' defines a hyperlink
        href = tag.get('href')
        if href:
            full = urljoin(url, href)
            links.append((tag.get_text(strip=True), full))
    # just print links underneath for now?
    for link in links:
        print(f'{link}')
    
    print(f'**********************************************************')
    
    print(f'\n==========================================================\n')
    # ^ footer ^