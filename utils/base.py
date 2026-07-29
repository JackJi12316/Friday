import requests
from langchain.tools import tool

import requests 

def get_external_ip():
    try:
        ip = requests.get('https://ident.me').text.strip()
        return ip
    except:
        return None

    
def get_location():
    from bs4 import BeautifulSoup as bsp
    res1=requests.get('http://ip.cip.cc/')
    print(res1.text)
    headers={
	    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:80.0) Gecko/20100101 Firefox/80.0',
    }
    res2=requests.get('http://www.cip.cc/',headers=headers)
    soup=bsp(res2.text,"html.parser")
    res2=soup.find_all('div',class_="data")[0].get_text()
    print(res2)

# @tool
# def get_location() -> str:
    
print(get_location())




