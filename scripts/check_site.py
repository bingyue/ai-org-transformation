# -*- coding: utf-8 -*-
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json
ROOT=Path(__file__).resolve().parents[1]/'site/dist'
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  if 'id' in attrs:self.ids.add(attrs['id'])
  for key in ['href','src']:
   if key in attrs:self.links.append(attrs[key])
parsers={}
for path in ROOT.glob('*.html'):
 parser=Links();parser.feed(path.read_text());parsers[path.resolve()]=parser
errors=[]
for path,parser in parsers.items():
 for link in parser.links:
  url=urlsplit(link)
  if url.scheme or url.netloc:continue
  target=(path.parent/unquote(url.path)).resolve() if url.path else path
  if not target.exists():errors.append((path.name,link))
  elif url.fragment and target in parsers and unquote(url.fragment) not in parsers[target].ids:errors.append((path.name,link))
assert not errors,errors
index=json.loads((ROOT/'search-index.json').read_text())
assert len(index)==23
assert any('学习债务' in x['text'] for x in index)
assert len(parsers)==24
print('PASS: 24 HTML pages, all local assets/links/anchors, 23 search records')
