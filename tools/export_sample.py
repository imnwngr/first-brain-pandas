"""Produce a new allowlisted public sample DB from a local research map."""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3

def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('destination',type=Path);a=p.parse_args()
    if a.destination.exists():raise FileExistsError('Refusing overwrite')
    src=sqlite3.connect(a.source.resolve().as_uri()+'?mode=ro',uri=True)
    a.destination.parent.mkdir(parents=True,exist_ok=True)
    dst=sqlite3.connect(a.destination)
    for table in ('nodes','edges','evidence'):
        schema=src.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?",(table,)).fetchone()[0]
        dst.execute(schema)
        rows=src.execute('SELECT * FROM '+table).fetchall()
        if rows:dst.executemany('INSERT INTO '+table+' VALUES('+','.join('?' for _ in rows[0])+')',rows)
    dst.execute('CREATE TABLE attribution(post INTEGER PRIMARY KEY,url TEXT,author TEXT,author_url TEXT,license TEXT)')
    for (post,) in dst.execute('SELECT DISTINCT post FROM evidence').fetchall():
        url,owner,license=src.execute("SELECT url,owner,license FROM posts WHERE kind='answer' AND id=?",(post,)).fetchone()
        if license not in ('CC BY-SA 3.0','CC BY-SA 4.0'):raise ValueError('Review source license: '+str(license))
        owner=json.loads(owner)
        dst.execute('INSERT INTO attribution VALUES(?,?,?,?,?)',(post,url,owner.get('display_name','unknown'),owner.get('link',''),license))
    dst.execute('CREATE TABLE metadata(key TEXT PRIMARY KEY,value TEXT)')
    dst.executemany('INSERT INTO metadata VALUES(?,?)',[
      ('origin_sha256',hashlib.sha256(a.source.read_bytes()).hexdigest()),
      ('scope','28-node illustrative core, seven attributed excerpts; not whole corpus'),
      ('annotation_review','AI-assistant source review; no independent certification'),
      ('modifications','HTML removed and whitespace normalized in quoted excerpts; interpretations separate')])
    dst.commit();dst.close();src.close();print(a.destination)
if __name__=='__main__':main()
