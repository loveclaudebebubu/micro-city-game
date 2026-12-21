import re, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sem = open(os.path.join(D, '..', '..', 'seminars.html')).read()
style = re.search(r'<style>(.*?)</style>', sem, re.S).group(1)
stackjs = re.search(r'(<script>new MutationObserver.*?</script>)', sem, re.S).group(1)
katex = '\n'.join(l for l in sem.split('\n') if 'KaTeX' in l and '<script' in l)
body = open(os.path.join(D, 'body.html')).read()

def chart(W, H, xmax, ymax, xl, yl, draw):
    P = dict(l=46, r=14, t=14, b=40)
    sx = lambda x: P['l'] + x / xmax * (W - P['l'] - P['r'])
    sy = lambda y: H - P['b'] - y / ymax * (H - P['t'] - P['b'])
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" class="ch">',
         f'<line x1="{sx(0)}" y1="{sy(0)}" x2="{sx(xmax)}" y2="{sy(0)}" class="ax"/>',
         f'<line x1="{sx(0)}" y1="{sy(0)}" x2="{sx(0)}" y2="{sy(ymax)}" class="ax"/>',
         f'<text x="{sx(xmax)}" y="{H-8}" text-anchor="end" class="lb">{xl}</text>',
         f'<text x="{sx(0)+6}" y="{sy(ymax)+12}" class="lb">{yl}</text>']
    draw(s, sx, sy)
    s.append('</svg>')
    return ''.join(s)

def ppf(s, sx, sy):
    s.append(f'<line x1="{sx(0)}" y1="{sy(150)}" x2="{sx(600)}" y2="{sy(0)}" class="c1"/>')
    for x, y, n in [(200, 100, 'A (200; 100)'), (280, 80, 'B (280; 80)')]:
        s.append(f'<line x1="{sx(x)}" y1="{sy(y)}" x2="{sx(x)}" y2="{sy(0)}" class="gd"/><line x1="{sx(0)}" y1="{sy(y)}" x2="{sx(x)}" y2="{sy(y)}" class="gd"/>')
        s.append(f'<circle cx="{sx(x)}" cy="{sy(y)}" r="5" class="pt"/><text x="{sx(x)+8}" y="{sy(y)-8}" class="tx">{n}</text>')
    for v in [150]: s.append(f'<text x="{sx(0)-6}" y="{sy(v)+4}" text-anchor="end" class="tk">{v}</text>')
    for v in [200, 280, 600]: s.append(f'<text x="{sx(v)}" y="{sy(0)+16}" text-anchor="middle" class="tk">{v}</text>')
    s.append(f'<text x="{sx(380)}" y="{sy(70)}" class="tx c1t">D = 150 − K/4</text>')

def cem(s, sx, sy):
    s.append(f'<line x1="{sx(0)}" y1="{sy(33)}" x2="{sx(20)}" y2="{sy(13)}" class="c1"/><text x="{sx(19.6)}" y="{sy(13)+18}" text-anchor="end" class="tx c1t">спрос</text>')
    s.append(f'<line x1="{sx(0)}" y1="{sy(33)}" x2="{sx(16.5)}" y2="{sy(0)}" class="c3"/><text x="{sx(13)}" y="{sy(3)}" class="tx c3t">MR</text>')
    s.append(f'<line x1="{sx(0)}" y1="{sy(1)}" x2="{sx(16.5)}" y2="{sy(34)}" class="c2"/><text x="{sx(16.6)}" y="{sy(34)+14}" class="tx c2t">MC</text>')
    s.append(f'<line x1="{sx(0)}" y1="{sy(23)}" x2="{sx(20)}" y2="{sy(23)}" class="c4"/><text x="{sx(20)}" y="{sy(23)-6}" text-anchor="end" class="tx c4t">мировая цена 23</text>')
    for x, y in [(8, 25), (10, 23), (11, 23)]:
        s.append(f'<line x1="{sx(x)}" y1="{sy(y)}" x2="{sx(x)}" y2="{sy(0)}" class="gd"/><circle cx="{sx(x)}" cy="{sy(y)}" r="4.5" class="pt"/>')
    s.append(f'<line x1="{sx(0)}" y1="{sy(25)}" x2="{sx(8)}" y2="{sy(25)}" class="gd"/><text x="{sx(0)-6}" y="{sy(25)+4}" text-anchor="end" class="tk">25</text><text x="{sx(0)-6}" y="{sy(23)+12}" text-anchor="end" class="tk">23</text>')
    for v in [8, 10, 11]: s.append(f'<text x="{sx(v)}" y="{sy(0)+16}" text-anchor="middle" class="tk">{v}</text>')
    s.append(f'<line x1="{sx(10)}" y1="{sy(21)}" x2="{sx(11)}" y2="{sy(21)}" class="c2" style="stroke-width:2"/><text x="{sx(11.3)}" y="{sy(21)+4}" class="tx">экспорт 1</text>')

body = body.replace('SVG_PPF', chart(560, 300, 650, 170, 'кресла, K', 'диваны, D', ppf))
body = body.replace('SVG_CEM', chart(560, 320, 20, 36, 'Q', 'p', cem))
book = sys.argv[1] if len(sys.argv) > 1 else 'https://claude.ai/artifact/2Rq2eAxitV1UKstwsqryNL'
semu = sys.argv[2] if len(sys.argv) > 2 else 'https://claude.ai/artifact/Bcq7T8Dx5WLATaV4PEABAH'
out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(D, 'exam1.html')
body = body.replace('BOOK_URL', book).replace('SEM_URL', semu)
css = '''
.card h3.st{font-size:17px;margin:16px 0 6px;color:var(--ink)}
.card .sol p{margin:0 0 8px}
.mine{margin-top:14px;border-radius:12px;padding:12px 14px;background:var(--warn);border-left:4px solid var(--acc)}
.mine.ok{background:color-mix(in srgb,var(--ok) 12%,var(--panel));border-left-color:var(--ok)}
.sim{margin:12px 0 0;font-size:14px;color:var(--mute)}.sim a{color:var(--acc)}
.chk{color:var(--mute);font-size:15px}
td.lost{color:var(--acc);font-weight:700}
table.tf1 td{text-align:left;vertical-align:top}table.tf1 td:first-child{font-weight:700}
table.tf1 td.yes{color:var(--ok);font-weight:800}table.tf1 td.no{color:var(--acc);font-weight:800}
table.tf1 tr.miss td:first-child{box-shadow:inset 4px 0 0 var(--acc)}
table.tf1 td:nth-child(2){min-width:220px}table.tf1 td:nth-child(4){min-width:240px}
figure.fg{margin:12px 0;background:var(--soft);border-radius:12px;padding:10px}
figure.fg figcaption{font-size:13px;color:var(--mute);margin-top:4px}
svg.ch{width:100%;max-width:560px;height:auto;display:block}
svg.ch .ax{stroke:var(--ink);stroke-width:1.5}svg.ch .gd{stroke:var(--mute);stroke-dasharray:4 4;stroke-width:1}
svg.ch .c1{stroke:var(--acc2);stroke-width:3}svg.ch .c2{stroke:var(--acc);stroke-width:3}svg.ch .c3{stroke:var(--mute);stroke-width:2;stroke-dasharray:7 5}svg.ch .c4{stroke:var(--ok);stroke-width:2.5}
svg.ch .pt{fill:var(--ink)}svg.ch text{font-family:"Golos Text",system-ui,sans-serif;fill:var(--ink)}
svg.ch .lb{font-size:13px;font-weight:600}svg.ch .tk{font-size:12px;fill:var(--mute)}svg.ch .tx{font-size:13px}
svg.ch .c1t{fill:var(--acc2)}svg.ch .c2t{fill:var(--acc)}svg.ch .c3t{fill:var(--mute)}svg.ch .c4t{fill:var(--ok)}
nav.sems a span.cnt{font-weight:600}
.card{overflow:hidden}
.f{max-width:100%;overflow-x:auto;overflow-y:hidden}
'''
page = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Микроэкономика: разбор экзамена, вариант 1</title>
<meta name="claude:search" content="Разбор экзаменационного варианта 1 по микроэкономике: 8 заданий на 100 баллов — верно/неверно, граница производственных возможностей, оптимум потребителя Кобба-Дугласа, число фирм на конкурентном рынке такси, монополия и открытие внешней торговли цементом, индекс Лернера, равновесие Нэша для Омана и Кувейта, подоходный налог на рынке труда. Условия, решения по шагам, графики и разбор ошибок проверенной работы.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{style}{css}</style>
{stackjs}
</head>
<body>
{body}
{katex}
</body>
</html>'''
open(out, 'w').write(page)
print('ok', len(page))
