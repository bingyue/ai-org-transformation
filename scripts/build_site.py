# -*- coding: utf-8 -*-
from pathlib import Path
import json,re,shutil,html,posixpath
import markdown
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'site/dist'
OUT.mkdir(parents=True,exist_ok=True)
shutil.copytree(ROOT/'site/assets',OUT/'assets',dirs_exist_ok=True)
records=[]
for f in sorted((ROOT/'site/content').glob('*.md')):
 text=f.read_text(); title=re.search(r'^# (.+)',text,re.M).group(1)
 records.append({'id':f.stem,'title':title,'text':text,'group':'全书阅读','source':'site/content/'+f.name})
for folder,label in [('frameworks','方法框架'),('toolkits','实践工具'),('cases/examples','演示案例')]:
 for f in sorted((ROOT/folder).glob('*.md')):
  if f.name=='README.md':continue
  text=f.read_text();records.append({'id':f.stem,'title':re.search(r'^# (.+)',text,re.M).group(1),'text':text,'group':label,'source':folder+'/'+f.name})
nav=''
for group in ['全书阅读','方法框架','实践工具','演示案例']:
 nav+=f'<h3>{group}</h3>'+''.join(f'<a href="{r["id"]}.html">{html.escape(r["title"])}</a>' for r in records if r['group']==group)
def shell(title,body,reading=False,toc=''):
 return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="智能的再分工：邴越，AI时代的FDE转型与组织管理变革。全书阅读、方法框架与实践工具。"><title>{html.escape(title)} · 智能的再分工</title><link rel="icon" href="assets/book-cover.png"><link rel="stylesheet" href="assets/style.css"><script defer src="assets/app.js"></script></head><body><a class="skip" href="#main">跳到正文</a><div id="progress"></div><header><a class="brand" href="index.html">智能的再分工 <span>THE NEW DIVISION OF INTELLIGENCE</span></a><nav><a href="第01章.html">阅读</a><a href="index.html#practice">实践</a><a href="index.html#author">作者</a><a href="https://github.com/bingyue/ai-org-transformation">GitHub ↗</a><button id="search-open">搜索 /</button><button id="theme" aria-label="切换深浅主题">◐</button></nav></header>{'<button class="mobile-nav" aria-expanded="false">章节目录 ☰</button>' if reading else ''}<div class="{'layout' if reading else 'home'}">{f'<aside class="sidebar">{nav}</aside>' if reading else ''}<main id="main">{body}</main>{f'<aside class="toc"><p>本页目录</p>{toc}</aside>' if reading else ''}</div><footer>邴越 · 越哥聊AI <span>FDE前线 / FDE中国</span><p>阅读、理解与实践 AI 时代的组织变革。书稿及封面保留权利。</p></footer><dialog id="search-dialog"><form method="dialog"><button class="close" aria-label="关闭搜索">关闭 ×</button></form><label for="query">搜索全书与实践工具</label><input id="query" type="search" placeholder="试试：决策权、学习债务、FDE"><p id="search-status" aria-live="polite"></p><div id="results"></div></dialog></body></html>'''
for i,r in enumerate(records):
 md=markdown.Markdown(extensions=['tables','fenced_code','toc'],extension_configs={'toc':{'permalink':False}})
 body=md.convert(r['text'])
 # Repository-relative source links resolve to the original GitHub documents.
 def resolve_link(match):
  target=posixpath.normpath(posixpath.join(posixpath.dirname(r['source']),match.group(1)))
  fragment=match.group(2) or ''
  local=next((item['id']+'.html' for item in records if item['source']==target),None)
  return 'href="'+(local or 'https://github.com/bingyue/ai-org-transformation/blob/main/'+target)+fragment+'"'
 body=re.sub(r'href="([^":]+\.md)(#[^"]*)?"',resolve_link,body)
 prev=records[i-1] if i else None; nxt=records[i+1] if i+1<len(records) else None
 pager='<div class="pager">'+(f'<a href="{prev["id"]}.html">← {html.escape(prev["title"])}</a>' if prev else '<span></span>')+(f'<a href="{nxt["id"]}.html">{html.escape(nxt["title"])} →</a>' if nxt else '')+'</div>'
 meta=f'<div class="eyebrow">{r["group"]} / SECOND EDITION</div><div class="reading-meta">邴越 · 约 {max(1,len(r["text"])//450)} 分钟阅读 <button onclick="window.print()">打印 / 保存 PDF</button></div>'
 (OUT/(r['id']+'.html')).write_text(shell(r['title'],meta+'<article>'+body+'</article>'+pager,True,md.toc))
chapters=''.join(f'<a class="chapter" href="{r["id"]}.html"><span>{i+1:02}</span><h3>{html.escape(re.sub(r"^第[0-9]+章[　 ]*", "",r["title"]))}</h3><b>↗</b></a>' for i,r in enumerate(records[:12]))
practice=''.join(f'<a class="tool" href="{r["id"]}.html"><span>{r["group"]}</span><h3>{r["title"]}</h3><b>打开 →</b></a>' for r in records[12:])
body=f'''<section class="hero"><div><div class="eyebrow">FDE 前线 · 组织变革书系 / 02</div><h1>智能的<br><em>再分工</em><span>AI 时代，重新安排<br>工作、权力与责任。</span></h1><p class="intro">当执行变快，组织还需要回答什么？<br>从一段真实工作出发，理解人、AI 与组织之间的新关系。</p><div class="actions"><a class="primary" href="第01章.html">开始阅读 ↗</a><a href="#contents">浏览全书目录 ↓</a></div><a id="resume" hidden></a><div class="byline">邴越 <span>越哥聊AI · FDE前线 · FDE中国</span></div></div><figure><img src="assets/book-cover.png" alt="《智能的再分工》第二版封面：AI时代的FDE转型与组织管理变革"><figcaption>第二版 / 四篇 · 十二章 / 2026</figcaption></figure></section><section class="manifesto"><span>本书关心的事</span><h2>工具带来能力。<br>组织让能力成为共同的结果。</h2><p>谁接触问题，谁掌握知识，谁有权选择，谁承担后果，以及谁能够从今天的实践中成长为明天的专家。</p></section><section id="contents"><div class="section-head"><div class="eyebrow">01 / READ THE BOOK</div><h2>一部关于组织的书，<br>十二个重新出发的问题。</h2><p>企业与分工 → 知识、权力与FDE → 工作、利益与人才 → 边界、治理与迁移</p></div><div class="chapters">{chapters}</div></section><section id="practice"><div class="section-head"><div class="eyebrow">02 / PUT IT INTO PRACTICE</div><h2>从读懂，到做一次真实的改变。</h2><p>项目新增框架与模板，配合书稿使用。演示案例为虚构情境。</p></div><div class="tools">{practice}</div></section><section id="author" class="author"><div class="eyebrow">03 / AUTHOR & COMMUNITY</div><h2>邴越 <span>越哥聊AI</span></h2><p>围绕 AI 时代的组织变革、FDE 实践与人机协作，持续整理问题、方法与经验。</p><div class="brands"><span>FDE前线</span><span>FDE中国</span></div><a href="https://github.com/bingyue/ai-org-transformation/issues">参与讨论与共建 ↗</a></section>'''
(OUT/'index.html').write_text(shell('AI时代组织变革',body))
(OUT/'search-index.json').write_text(json.dumps([{'title':r['title'],'url':r['id']+'.html','text':re.sub(r'[#*|`>]+',' ',r['text'])} for r in records],ensure_ascii=False))
print(f'Built {len(records)+1} pages in {OUT}')
