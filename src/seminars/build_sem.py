import re, json, html, base64, os
D = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(D, '..', 'parts') + '/'
IMG = os.path.join(D, 'img') + '/'
items = json.load(open(os.path.join(D, 'items.json')))
import sys; sys.path.insert(0, D)

# ---------- overrides ----------
OV = {}
for blk in re.split(r'^=== ', open(os.path.join(D, 'overrides.txt')).read(), flags=re.M)[1:]:
    k, body = blk.split('\n', 1)
    OV[k.strip()] = [l for l in body.rstrip('\n').split('\n')]

MATH = re.compile('[\U0001D400-\U0001D7FF]')
SUB = re.compile(r'^\s*(?:[a-l]|i{1,3})\.\s')

def join_lines(lines):
    """PDF lines -> logical lines (paragraphs / sub-items)."""
    out = []
    for raw in lines:
        l = raw.strip()
        if not l: continue
        if re.fullmatch(r'[\d\s]{1,4}', l) or (MATH.search(l) and len(l) < 6):  # stray page numbers / fraction pieces
            continue
        if SUB.match(l) or l.startswith('•') or l.startswith('{') or not out:
            out.append(l)
        else:
            prev = out[-1]
            out[-1] = prev + ('' if re.search(r'[а-яА-Яa-z]-$', prev) else ' ') + l
    return out

from auto import demath
def esc(s):
    s = html.escape(s, quote=False)
    return MATH2.sub(lambda m: '<i>' + ''.join(demath(c) for c in m.group(0)) + '</i>', s)
MATH2 = re.compile('[\U0001D400-\U0001D7FF]+')

def render(lines, from_override):
    """logical lines -> html"""
    h = []; ul = []; tbl = []
    def flush():
        nonlocal ul, tbl
        if ul: h.append('<ol class="sub">' + ''.join(ul) + '</ol>'); ul = []
        if tbl:
            rows = tbl
            head = '<tr>' + ''.join(f'<th>{c}</th>' for c in rows[0]) + '</tr>'
            body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows[1:])
            h.append(f'<div class="tw"><table class="ct">{head}{body}</table></div>'); tbl = []
    for l in lines:
        t = l if from_override else esc(l)
        if l.startswith('|'):
            if ul: flush()
            tbl.append([c.strip() for c in l.strip('|').split('|')]); continue
        if tbl: flush()
        m = re.match(r'^\s*((?:[a-l]|i{1,3}))\.\s(.*)$', l)
        if m:
            body = m.group(2) if from_override else esc(m.group(2))
            ul.append(f'<li><b class="lt">{m.group(1)})</b> {body}</li>'); continue
        if l.startswith('> '):
            ul.append(f'<li class="nest">↳ {t[2:] if from_override else esc(l[2:])}</li>'); continue
        if l.startswith('•'):
            ul.append(f'<li class="bul">{t[1:].strip()}</li>'); continue
        flush()
        mi = re.match(r'^\[img:(\w+)\]$', l)
        if mi:
            b = base64.b64encode(open(IMG + mi.group(1) + '-000.png', 'rb').read()).decode()
            h.append(f'<img class="fig" alt="Рисунок к заданию" src="data:image/png;base64,{b}">'); continue
        if l.startswith('\\['): h.append(t); continue
        h.append(f'<p>{t}</p>')
    flush()
    return '\n'.join(h)

def cond_lines(sem, key):
    k = f'{sem}:{key}'
    if k in OV: return OV[k], True
    for it in items[sem]['items']:
        if it['kind'] + str(it['num']) == key:
            return join_lines(it['lines']), False
    raise KeyError(k)

# ---------- solutions from textbook parts ----------
SEMMAP = {}  # sem -> list of (label, sol_html, summary)
for f in ['01','02','03','04','05','06','07','08','09','10','11']:
    s = open(PARTS + f + '.html').read()
    s = s.split('<section class="ch" id="cheat"')[0]
    for hw in re.split(r'<div class="hw">', s)[1:]:
        hd = re.search(r'<h3>(.*?)</h3>', hw).group(1)
        n = re.search(r'№(\d+)', hd).group(1).zfill(2)
        lst = SEMMAP.setdefault(n, [])
        for m in re.finditer(r'<details class="t"><summary><span class="n">(.*?)</span><span>(.*?)</span><span class="tg">(.*?)</span></summary><div class="sol">(.*?)</div></details>', hw, re.S):
            lst.append(dict(label=m.group(1), summ=m.group(2), tag=m.group(3), sol=m.group(4), chap=int(f)))

def keys_for(label):
    q = 'В' if label.startswith('В') else ''
    core = label[1:] if q else label
    core = core.replace('*', '')
    m = re.fullmatch(r'(\d+)[–-](\d+)', core)
    if m: return [q + str(i) for i in range(int(m.group(1)), int(m.group(2)) + 1)], None
    m = re.fullmatch(r'(\d+)([a-l])', core)
    if m: return [q + m.group(1)], m.group(2)
    if core == '(a–e)': return ['В3'], 'a-e'
    return [q + core], None

def sub_part(lines, which):
    """pick intro + one sub-item (or a-e) from logical lines"""
    intro = [l for l in lines if not SUB.match(l)][:1]
    subs = [l for l in lines if SUB.match(l)]
    if which == 'a-e': return ['Оцените следующие утверждения в терминах «верно/неверно»:'] + subs
    return intro + [l for l in subs if l.startswith(which + '.')]

SEMS = ['01','02','03','04','05','06','07','08','09','11','12','13','14','16']
TOPIC = {}
for n in SEMS:
    t = re.search(r'«(.*?)»', items[n]['title'])
    TOPIC[n] = t.group(1) if t else ''
TOPIC['09'] = 'Затраты, результаты производства и прибыль'
CHAP = {'01':1,'02':2,'03':2,'04':3,'05':3,'06':4,'07':4,'08':5,'09':6,'11':7,'12':8,'13':9,'14':10,'16':11}
BOOK = 'BOOK_URL'

sections = []; nav = []; total = 0
for n in SEMS:
    cards = []
    for i, it in enumerate(SEMMAP[n]):
        keys, part = keys_for(it['label'])
        if n == '07' and it['label'] == 'В3': part = 'intro'
        blocks = []
        for k in keys:
            lines, ov = cond_lines(n, k)
            if part == 'intro':
                lines = [l for l in lines if not SUB.match(l)]
            elif part:
                lines = sub_part(lines, part)
            blocks.append(render(lines, ov))
        isq = it['label'].startswith('В')
        num = it['label'][1:] if isq else it['label']
        if num == '(a–e)': num = '3 (a–e)'
        kind = 'Вопрос' if isq else 'Задача'
        cid = f's{n}-{i+1}'
        total += 1
        cards.append(f'''<article class="card" id="{cid}" data-sem="{n}">
<header><span class="no">{kind} {esc(num)}</span><span class="tg">{esc(it["tag"])}</span><label class="done"><input type="checkbox" data-id="{cid}"> решено</label></header>
<div class="cond">{''.join(blocks)}</div>
<details class="solbox"><summary><span class="show">Показать решение</span><span class="hide">Скрыть решение</span></summary><div class="sol">{it["sol"]}</div></details>
</article>''')
    sn = '9–10' if n == '09' else str(int(n))
    title = f'Семинар{" " if n!="09" else "ы "}№{sn}'
    nav.append(f'<a href="#sem{n}"><b>№{sn}</b><span class="cnt" data-sem="{n}">0/{len(cards)}</span></a>')
    sections.append(f'''<section class="sem" id="sem{n}">
<div class="semhead"><div><h2>{title}</h2><p>{esc(TOPIC[n])} · {len(cards)} заданий</p></div><a class="book" href="{BOOK}#t{CHAP[n]}" target="_blank" rel="noopener">Теория: глава {CHAP[n]} учебника →</a></div>
{''.join(cards)}
</section>''')

head = open(PARTS + '00_head.html').read()
style = re.search(r'<style>(.*?)</style>', head, re.S).group(1)
stackjs = re.search(r'(<script>new MutationObserver.*?</script>)', head, re.S).group(1)

page = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Микроэкономика: семинары — условия и решения</title>
<meta name="claude:search" content="Сборник всех заданий из домашних заданий к семинарам по микроэкономике (№1–14 и №16) с полными условиями и подробными решениями: тесты, верно/неверно, задачи на спрос и предложение, эластичность, полезность, издержки, конкуренцию, монополию, олигополию и рынки факторов. Можно отмечать решённые задания и открывать решения по одному или все сразу.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{style}
.top{{background:var(--ink);color:var(--bg);padding:40px 0 30px}}
.top .wrap{{max-width:980px}}
.top h1{{font-size:clamp(30px,5vw,48px);margin:0 0 10px;line-height:1.05}}
.top p{{margin:0 0 18px;opacity:.85;max-width:680px}}
.top .row{{display:flex;flex-wrap:wrap;gap:10px}}
.top .row a,.top .row button{{font:inherit;font-weight:600;font-size:15px;border-radius:10px;padding:10px 16px;border:1px solid color-mix(in srgb,var(--bg) 35%,transparent);background:transparent;color:var(--bg);text-decoration:none;cursor:pointer;min-height:44px}}
.top .row .pri{{background:var(--acc);border-color:var(--acc);color:#fff}}
nav.sems{{position:sticky;top:0;z-index:10;background:var(--bg);border-bottom:1px solid var(--line)}}
nav.sems .in{{display:flex;gap:6px;overflow-x:auto;padding:10px 20px;max-width:980px;margin:0 auto}}
nav.sems a{{flex:none;display:flex;flex-direction:column;align-items:center;text-decoration:none;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:6px 12px;font-size:14px;min-width:62px}}
nav.sems a .cnt{{font-size:12px;color:var(--mute)}}
nav.sems a.full .cnt{{color:var(--ok);font-weight:700}}
main.sp{{max-width:980px;margin:0 auto;padding:10px 20px 60px}}
.sem{{padding-top:30px;scroll-margin-top:70px}}
.semhead{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:10px;border-bottom:3px solid var(--ink);padding-bottom:10px;margin-bottom:16px}}
.semhead h2{{margin:0;font-size:clamp(24px,3.4vw,32px)}}
.semhead p{{margin:4px 0 0;color:var(--mute)}}
.semhead .book{{color:var(--acc);font-weight:600;text-decoration:none;font-size:15px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin-bottom:12px;scroll-margin-top:80px}}
.card.isdone{{border-color:color-mix(in srgb,var(--ok) 55%,var(--line))}}
.card header{{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin-bottom:8px}}
.card .no{{font-weight:800;color:var(--acc);font-size:17px}}
.card .tg{{font-size:12px;border:1px solid var(--line);border-radius:99px;padding:2px 9px;color:var(--mute)}}
.card .done{{margin-left:auto;font-size:14px;color:var(--mute);display:flex;gap:6px;align-items:center;cursor:pointer;min-height:32px}}
.card .done input{{width:18px;height:18px;accent-color:var(--ok)}}
.cond p{{margin:0 0 8px}}
.cond ol.sub{{list-style:none;padding-left:6px;margin:6px 0 8px}}
.cond ol.sub li{{margin:4px 0;padding-left:26px;text-indent:-26px}}
.cond ol.sub li.nest{{padding-left:48px;color:var(--mute)}}
.cond ol.sub li.bul{{padding-left:18px;text-indent:-12px}}
.cond ol.sub li.bul::before{{content:"• ";color:var(--acc)}}
.cond .lt{{display:inline-block;width:22px;text-indent:0;color:var(--mute)}}
.tw{{overflow-x:auto;margin:8px 0 10px}}
table.ct{{border-collapse:collapse;font-size:14px;min-width:100%}}
table.ct th,table.ct td{{border:1px solid var(--line);padding:6px 9px;text-align:center}}
table.ct th{{background:var(--soft)}}
table.ct td:first-child,table.ct th:first-child{{text-align:left}}
img.fig{{display:block;max-width:100%;margin:8px 0;background:#fff;border-radius:8px;padding:6px}}
.solbox{{margin-top:10px;border-top:1px dashed var(--line);padding-top:8px}}
.solbox>summary{{cursor:pointer;color:var(--acc);font-weight:600;list-style:none;display:inline-flex;align-items:center;gap:6px;min-height:36px}}
.solbox>summary::-webkit-details-marker{{display:none}}
.solbox>summary::before{{content:"▸";transition:transform .15s}}
.solbox[open]>summary::before{{transform:rotate(90deg)}}
.solbox .hide,.solbox[open] .show{{display:none}}.solbox[open] .hide{{display:inline}}
.solbox .sol{{padding:8px 0 0}}
html,body{{overflow-x:clip}}
.card{{min-width:0;overflow-wrap:break-word}}
.katex-display{{overflow-x:auto;overflow-y:hidden;padding:2px 0}}
.card .katex{{white-space:normal}}
footer.sf{{max-width:980px;margin:0 auto;padding:0 20px 50px;color:var(--mute);font-size:14px}}
@media print{{nav.sems,.top .row,.card .done{{display:none}}.solbox>summary{{display:none}}.solbox .sol{{display:block}}.card{{break-inside:avoid}}}}
</style>
{stackjs}
</head>
<body>
<header class="top"><div class="wrap">
<h1>Семинары по микроэкономике: условия и решения</h1>
<p>Все задания из ДЗ к семинарам №1–14 и №16 ({total} пунктов): полные условия как в файлах преподавателя, под каждым — подробное решение. Сначала попробуйте решить сами, потом откройте решение и отметьте задание как решённое.</p>
<div class="row"><button class="pri" id="all">Показать все решения</button><a href="{BOOK}" target="_blank" rel="noopener">Учебник</a><a id="gl" href="GAME_URL" target="_blank" rel="noopener">Игра «Микро-Сити»</a></div>
</div></header>
<nav class="sems" aria-label="Семинары"><div class="in">{''.join(nav)}</div></nav>
<main class="sp">
{''.join(sections)}
</main>
<footer class="sf">Нумерация совпадает с файлами ДЗ. Близкие теоретические вопросы иногда объединены в один пункт (например, «В2–3»). ДЗ №15 среди присланных файлов не было. Отметки «решено» сохраняются в этом браузере.</footer>
<script>
{{
const KEY='micro-sem-done';let done={{}};
try{{done=JSON.parse(localStorage.getItem(KEY)||'{{}}')}}catch(e){{}}
const save=()=>{{try{{localStorage.setItem(KEY,JSON.stringify(done))}}catch(e){{}}}};
function counts(){{
  document.querySelectorAll('nav.sems .cnt').forEach(c=>{{const s=c.dataset.sem;const all=document.querySelectorAll('.card[data-sem="'+s+'"]').length;const d=[...document.querySelectorAll('.card[data-sem="'+s+'"] input')].filter(i=>i.checked).length;c.textContent=d+'/'+all;c.parentElement.classList.toggle('full',d===all)}});
}}
document.querySelectorAll('.card .done input').forEach(i=>{{i.checked=!!done[i.dataset.id];i.closest('.card').classList.toggle('isdone',i.checked);
  i.addEventListener('change',()=>{{if(i.checked)done[i.dataset.id]=1;else delete done[i.dataset.id];i.closest('.card').classList.toggle('isdone',i.checked);save();counts()}})}});
counts();
const b=document.getElementById('all');let open=false;
b.addEventListener('click',()=>{{open=!open;document.querySelectorAll('.solbox').forEach(d=>d.open=open);b.textContent=open?'Скрыть все решения':'Показать все решения'}});
const gl=document.getElementById('gl');if(!gl.getAttribute('href'))gl.remove();
function openHash(){{const el=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(el&&el.classList.contains('card'))el.querySelector('.solbox').open=true}}
addEventListener('hashchange',openHash);openHash();
}}
</script>
KATEXJS
</body>
</html>'''
import sys as _s
book = _s.argv[1] if len(_s.argv) > 1 else 'https://claude.ai/artifact/2Rq2eAxitV1UKstwsqryNL'
game = _s.argv[2] if len(_s.argv) > 2 else 'https://claude.ai/artifact/6xSYu2Z291zVehF59pCeCC'
out = _s.argv[3] if len(_s.argv) > 3 else os.path.join(D, 'seminars.html')
tail=open(PARTS+'99_tail.html').read()
kjs='\n'.join(l for l in tail.split('\n') if 'KaTeX' in l)
page = page.replace('KATEXJS', kjs).replace('BOOK_URL', book).replace('GAME_URL', game)
open(out, 'w').write(page)
print('cards', total, 'bytes', len(page))
