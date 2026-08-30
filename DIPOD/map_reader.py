import json
import sqlite3
from pathlib import Path

def read_node(path,seed='row_growth',budget=40):
    if type(budget) is not int or not 0<=budget<=1000:
        raise ValueError('budget must be an integer between 0 and 1000')
    db=sqlite3.connect(Path(path).resolve().as_uri()+'?mode=ro',uri=True)
    try:
        if not db.execute('SELECT 1 FROM nodes WHERE id=?',(seed,)).fetchone():
            return {'status':'UNKNOWN_NODE','nodes':[],'edges':[],'evidence':[]}
        queue=[seed];seen=set();nodes=[];edges=[]
        while queue and len(seen)<budget:
            key=queue.pop(0)
            if key in seen:continue
            seen.add(key)
            row=db.execute('SELECT id,label,type,payload FROM nodes WHERE id=?',(key,)).fetchone()
            if row is None:raise ValueError('Dangling node reference: '+key)
            nodes.append({'id':row[0],'label':row[1],'type':row[2],'details':json.loads(row[3])})
            for a,b,relation,e,status in db.execute('SELECT * FROM edges WHERE source=? ORDER BY target,relation',(key,)):
                edges.append({'source':a,'target':b,'relation':relation,'evidence':e,'status':status})
                if b not in seen:queue.append(b)
        evidence=[]
        for eid in sorted({e['evidence'] for e in edges if e['evidence'] is not None}):
            row=db.execute('SELECT e.id,e.quote,e.interpretation,a.url,a.author,a.author_url,a.license FROM evidence e JOIN attribution a ON e.post=a.post WHERE e.id=?',(eid,)).fetchone()
            if row is None:raise ValueError('Missing attribution or evidence')
            evidence.append(dict(zip(('id','quote','interpretation','url','author','author_url','license'),row)))
        return {'status':'BUDGET_LIMIT' if any(x not in seen for x in queue) else 'COMPLETE',
                'nodes':nodes,'edges':edges,'evidence':evidence,
                'boundary_nodes':sorted({e['target'] for e in edges}-seen)}
    finally:db.close()
