import re,html
SEM='https://claude.ai/artifact/Bcq7T8Dx5WLATaV4PEABAH'
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'parts')+'/'
files=['01','02','03','04','05','06','07','08','09','10','11']
LECT={1:'Лекция 1',2:'Лекция 2',3:'Лекция 3',4:'Лекция 4',5:'Лекция 5',6:'Лекция 6',7:'Лекция 7',8:'Лекция 8',9:'Лекция 9',10:'Лекция 10',11:'—'}
strip=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
def short(s,n=80):
    s=strip(s)
    return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+'…'
chapters=[];bodies=[]
for f in files:
    s=open(P+f+'.html').read()
    ch=int(f)
    title=strip(re.search(r'<h2>(.*?)</h2>',s).group(1))
    sub=strip(re.search(r'class="sub">(.*?)</div>',s).group(1))
    # split off cheat sheet in 11
    secs=[];hws=[]
    # theory h3 (not inside hw): process sequentially
    out=[];pos=0;k=0;hwk=0;inhw=False
    tokens=re.split(r'(<div class="hw">|<h3>.*?</h3>|<details class="t">|<section class="ch" id="cheat")',s,flags=re.S)
    cur_hw=None;stop=False
    for tk in tokens:
        if tk.startswith('<section class="ch" id="cheat"'):stop=True
        if stop:out.append(tk);continue
        if tk=='<div class="hw">':
            hwk+=1;inhw=True;cur_hw={'id':f't{ch}-hw{hwk}','tasks':[]};hws.append(cur_hw)
            out.append(f'<div class="hw" id="t{ch}-hw{hwk}">');continue
        if tk.startswith('<h3>'):
            if inhw and cur_hw is not None and 'name' not in cur_hw:
                cur_hw['name']=strip(re.sub(r'<small>.*?</small>','',tk))
                out.append(tk)
            else:
                k+=1;sid=f't{ch}-s{k}';secs.append((sid,strip(tk)));out.append(tk.replace('<h3>',f'<h3 id="{sid}">',1))
            continue
        if tk=='<details class="t">':
            j=len(cur_hw['tasks'])+1;tid=f"{cur_hw['id']}-{j}";cur_hw['tasks'].append(tid)
            out.append(f'<details class="t" id="{tid}">');continue
        out.append(tk)
    s=''.join(out)
    # collect task labels
    for hw in hws:
        labs=[]
        for tid in hw['tasks']:
            m=re.search(rf'id="{tid}"><summary><span class="n">(.*?)</span><span>(.*?)</span>',s,re.S)
            labs.append((tid,strip(m.group(1)),short(m.group(2))))
        hw['labs']=labs
        hw['name']=hw['name'].replace('Разбор ','')
    chapters.append(dict(ch=ch,title=title,sub=sub,secs=secs,hws=hws))
    bodies.append(s)
# build TOC
def chap_html(c):
    secs=''.join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i,t in c['secs'])
    hw=''
    for h in c['hws']:
        chips=''.join(f'<a class="tk" href="#{tid}" title="{html.escape(t)}">{html.escape(n)}</a>' for tid,n,t in h['labs'])
        hw+=f'<div class="tochw"><a href="#{h["id"]}"><b>{html.escape(h["name"])}</b></a> <span>{len(h["labs"])} заданий</span><div class="tks">{chips}</div></div>'
    return f'<article class="tocch"><a class="tochead" href="#t{c["ch"]}"><span class="chnum">{c["ch"]}</span><span><b>{html.escape(c["title"])}</b><small>{html.escape(c["sub"])}</small></span></a><ol class="tocsec">{secs}</ol>{hw}</article>'
total=sum(len(h['labs']) for c in chapters for h in c['hws'])
rows=''
for c in chapters:
    for h in c['hws']:
        rows+=f'<tr><td>{html.escape(re.sub(r"ДЗ к семинар(у|ам) ","ДЗ ",h["name"]))}</td><td><a href="#{h["id"]}">Глава {c["ch"]}</a></td><td>{len(h["labs"])}</td><td class="okc">разобраны все</td></tr>'
lrows=''.join(f'<tr><td>{LECT[c["ch"]]}</td><td><a href="#t{c["ch"]}">Глава {c["ch"]}. {html.escape(c["title"])}</a></td><td>{len(c["secs"])}</td></tr>' for c in chapters if c['ch']<=10)
toc=f'''<section class="ch" id="contents"><div class="wrap"><div class="col" style="max-width:none">
<div class="chhead"><div class="chnum">≡</div><div><h2>Содержание</h2><div class="sub">11 глав · 10 лекций · ДЗ к семинарам №1–14 и №16 · {total} разобранных заданий</div></div></div>
<p>Полные условия всех заданий ДЗ вместе с решениями собраны на отдельной странице: <a href="{SEM}" target="_blank" rel="noopener">Семинары: условия и решения</a>. Здесь нажмите на название главы, раздела или номер задания, чтобы перейти к нему. Задание откроется вместе с решением. «В» перед номером — теоретический вопрос из ДЗ, звёздочка — задача повышенной сложности.</p>
<div class="tocgrid">{''.join(chap_html(c) for c in chapters)}
<article class="tocch"><a class="tochead" href="#cheat"><span class="chnum">Σ</span><span><b>Шпаргалка формул</b><small>Всё главное на одной странице</small></span></a></article></div>
<details class="cover"><summary><b>Проверка охвата курса: лекции и семинары</b> <span>все 10 лекций и все присланные ДЗ</span></summary>
<div class="covgrid"><div><h3>Лекции</h3><table class="num"><tr><th>Лекция</th><th>Где в учебнике</th><th>Разделов</th></tr>{lrows}</table></div>
<div><h3>Домашние задания</h3><table class="num"><tr><th>ДЗ</th><th>Где</th><th>Заданий</th><th></th></tr>{rows}</table></div></div>
<p class="sub" style="margin-top:12px">Нумерация заданий совпадает с файлами ДЗ. Некоторые близкие теоретические вопросы объединены в один пункт (например, «В2–3»). ДЗ №15 среди присланных файлов не было. Главу 11 «Рынки факторов» я написал по ДЗ №16: отдельной лекции по этой теме не было.</p></details>
</div></div></section>
'''
head=open(P+'00_head.html').read()
css='''.tocgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:14px;margin-top:18px}
.tocch{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.tochead{display:flex;gap:12px;align-items:center;text-decoration:none;color:var(--ink)}
.tochead .chnum{flex:none;width:44px;height:44px;font-size:20px}
.tochead b{display:block;font-size:17px;line-height:1.25}.tochead small{display:block;color:var(--mute);font-size:13px;margin-top:2px}
.tochead:hover b{color:var(--acc)}
.tocsec{margin:12px 0 0;padding-left:20px;font-size:15px;line-height:1.5}
.tocsec a{color:var(--ink);text-decoration:none}.tocsec a:hover{color:var(--acc);text-decoration:underline}
.tochw{margin-top:12px;border-top:1px dashed var(--line);padding-top:10px;font-size:14px}
.tochw>a{color:var(--acc);text-decoration:none}.tochw>span{color:var(--mute)}
.tks{display:flex;flex-wrap:wrap;gap:5px;margin-top:7px}
.tk{min-width:34px;height:30px;padding:0 7px;border-radius:7px;background:var(--soft);border:1px solid var(--line);display:inline-grid;place-items:center;color:var(--ink);text-decoration:none;font-weight:600;font-size:13px}
.tk:hover{background:var(--acc);color:#fff;border-color:var(--acc)}
.cover{margin-top:22px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px 18px}
.cover>summary{cursor:pointer;display:flex;flex-wrap:wrap;gap:8px;align-items:baseline}.cover>summary span{color:var(--ok);font-size:14px}
.covgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:20px;margin-top:12px}
.covgrid table{width:100%;font-size:14px}.okc{color:var(--ok);font-weight:600}
'''
head=head.replace('</style>',css+'</style>',1)
head=head.replace('<a href="#t1">1. Наука</a>','<a href="#contents">Содержание</a><a href="#t1">1. Наука</a>',1)
head=head.replace('<a class="btn fill" href="#t1">Начать с главы 1</a>','<a class="btn fill" href="#t1">Начать с главы 1</a>\n<a class="btn" href="#contents">Содержание</a>\n<a class="btn" href="'+SEM+'" target="_blank" rel="noopener">Все задачи семинаров</a>',1)
tail=open(P+'99_tail.html').read()
js='''<script>
function openHash(){const h=decodeURIComponent(location.hash.slice(1));if(!h)return;const el=document.getElementById(h);if(!el)return;const d=el.tagName==='DETAILS'?el:el.closest('details');if(d)d.open=true;}
addEventListener('hashchange',openHash);openHash();
</script>
</body>'''
tail=tail.replace('</body>',js,1)
main_idx=head.rfind('<main>')
assert main_idx>0
out=head[:main_idx+6]+'\n'+toc+''.join(bodies)+tail
open(os.path.join(D,'textbook.html'),'w').write(out)
print('tasks',total,[ (c['ch'],len(c['secs']),[len(h['labs']) for h in c['hws']]) for c in chapters])
