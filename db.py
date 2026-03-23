import sqlite3,os,dataclasses
from models import Article

TARGETED_DIR = ("./storage")
CHECK_FOLDER =os.path.isdir(TARGETED_DIR)
if not CHECK_FOLDER:
    os.makedirs(TARGETED_DIR)


con = sqlite3.connect('storage/articles.db')

con.execute('''
create Table IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    source TEXT,
    url TEXT NOT NULL UNIQUE,
    content TEXT NOT NULL,
    published_at TEXT);
''')



#sql = '''INSERT INTO articles(title, content ,url ,source, published_at)
#VALUES (?,?,?,?,?)'''

#dummy = Article("DummmyTitle","source","dummyurl.com","filled with content","a date that totally exists")

#cur = con.cursor()

#cur.execute(sql,dataclasses.astuple(dummy))

con.commit()


con.close()