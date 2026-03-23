from xml.etree import ElementTree
import requests,db,models

def fetch_feed():
    r = requests.get("https://feeds.bbci.co.uk/news/rss.xml")
    if r.status_code == 200:
        tree = ElementTree.fromstring(r.text).find("channel").findall("item")
        print(tree[0].find("title").text)

        



fetch_feed()