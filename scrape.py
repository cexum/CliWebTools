import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# ANSI color codes
# chatGPT nonsense..
BLUE = "\033[94m"
RESET = "\033[0m"

userinput = None
while userinput != "exit":
    userinput = input(f'? ')
    # figure out a better way to handle this
    url = 'https://' + userinput
    # get the html
    try:
        html = requests.get(url, timeout=15).text
    except:
        #print(f'') # error message here?
        continue

    # soup? ugh
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator='\n', strip=True) 

    # header 
    print(f'\n==========================================================')
    
    print(f'\nhtml')
    print(f'**********************************************************')
    print(f'{text[:2000]}') # slice to 2000
    print(f'**********************************************************')
    
    print(f'\nlinks:') # links section
    print(f'**********************************************************')
    
    # inspired by chatGPT...
    links = []
    for tag in soup.find_all('a'): # 'a' defines a hyperlink
        href = tag.get('href')
        if href:
            full = urljoin(url, href)
            links.append((tag.get_text(strip=True), full))
    # just print links underneath for now?
   
    for i, link in enumerate(links):
        linkurl = link[0]
        print(f'[{i}]\t {linkurl[:15]:<15} -> {link[1][:25]}') # [1] is the url [25] is max len of substring.. 
    
    print(f'**********************************************************')
    
    print(f'\n==========================================================\n')
    # ^ footer ^