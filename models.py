from dataclasses import dataclass

@dataclass
class Article:
    """Initial Definition of an article in the aggregator"""
    title: str
    source:str
    url: str
    content: str
    published_at: str
    #eventID