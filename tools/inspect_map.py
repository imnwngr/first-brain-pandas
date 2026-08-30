import argparse
import html
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from DIPOD.map_reader import read_node

def main():
    p=argparse.ArgumentParser();p.add_argument('node',nargs='?',default='row_growth');p.add_argument('--budget',type=int,default=40);p.add_argument('--html',type=Path)
    args=p.parse_args();result=read_node(ROOT/'data/fieldmap.db',args.node,args.budget)
    if args.html:
        args.html.parent.mkdir(parents=True,exist_ok=True)
        page='<meta charset="utf-8"><title>1st Brain: Pandas Map</title><style>body{max-width:1000px;margin:40px auto;font:17px/1.6 system-ui;padding:20px}pre{white-space:pre-wrap}article{border-bottom:1px solid #ccc;padding:15px}</style><h1>1st Brain: '+html.escape(args.node)+'</h1><p>Source-grounded annotations, not certified truth. Status: '+result['status']+'</p>'
        for n in result['nodes']:page+='<article><h2>'+html.escape(n['label'])+'</h2><pre>'+html.escape(json.dumps(n['details'],ensure_ascii=False,indent=2))+'</pre></article>'
        page+='<h2>Sources and interpretations</h2>'
        for e in result['evidence']:page+='<article><a href="'+html.escape(e['url'],quote=True)+'">'+html.escape(e['author'])+'</a> · '+html.escape(e['license'])+'<blockquote>'+html.escape(e['quote'])+'</blockquote><p>'+html.escape(e['interpretation'])+'</p></article>'
        with args.html.open('x',encoding='utf-8') as f:f.write(page)
        print(args.html)
    else:print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
