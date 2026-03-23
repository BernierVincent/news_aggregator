from xml.etree import ElementTree
import requests,db,models


feed = fetch_feed()

def fetch_feed():
    r = requests.get("https://feeds.bbci.co.uk/news/rss.xml")
    if r.status_code == 200:
        
        return ElementTree.fromstring(r.text).find("channel").findall("item")

        

#def  get_article_from_feed():