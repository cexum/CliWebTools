import requests
from bs4 import BeautifulSoup

userinput = None
while userinput != "exit":
    userinput = input(f'? ')
    #figure out a better way to handle this
    url = 'https://' + userinput
    #get the html
    try:
        html = requests.get(url, timeout=15).text
    except:
        print('did not fetch html')
        continue

    #soup? ugh
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator='\n', strip=True)    
    print(text[:2000]) #what does the [:n] do again?