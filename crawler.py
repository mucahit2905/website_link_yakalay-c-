from bs4 import BeautifulSoup
import requests

url="https://www.trendyol.com/"
foundlinks=[]

def make_request(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    return soup

def crawl(url):
    links=make_request(url)
    for link in links.find_all('a'):
        found_link=(link.get('href'))
        if found_link:
            if "#" in found_link:
                found_link=found_link.split("a")[0]
            if url in found_link and url not in foundlinks:
                foundlinks.append(found_link)
                print(found_link)
                crawl(found_link)

crawl(url)
