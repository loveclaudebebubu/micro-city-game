import os, sys
from common import *
body = open(os.path.join(D, 'body2.html')).read()

def tax(s, sx, sy):
    s.append(f'<rect x="{sx(0)}" y="{sy(9)}" width="{sx(30)-sx(0)}" height="{sy(6.5)-sy(9)}" fill="var(--ok)" opacity=".15"/>')
    s.append(f'<line x1="{sx(0)}" y1="{sy(15)}" x2="{sx(75)}" y2="{sy(0)}" class="c1"/><text x="{sx(62)}" y="{sy(3.6)}" class="tx c1t">D: Q = 75 − 5p</text>')
    s.append(f'<line x1="{sx(0)}" y1="{sy(5)}" x2="{sx(80)}" y2="{sy(9)}" class="c2"/><text x="{sx(80)}" y="{sy(9)+16}" text-anchor="end" class="tx c2t">S</text>')
    s.append(f'<line x1="{sx(0)}" y1="{sy(7.5)}" x2="{sx(80)}" y2="{sy(11.5)}" class="c3"/><text x="{sx(80)}" y="{sy(11.5)-6}" text-anchor="end" class="tx c3t">S + t</text>')
    for x, y in [(40, 7), (30, 9), (30, 6.5)]:
        s.append(f'<line x1="{sx(x)}" y1="{sy(y)}" x2="{sx(x)}" y2="{sy(0)}" class="gd"/><line x1="{sx(0)}" y1="{sy(y)}" x2="{sx(x)}" y2="{sy(y)}" class="gd"/><circle cx="{sx(x)}" cy="{sy(y)}" r="4.5" class="pt"/>')
    for v, d in [(9, 4), (7, 4), (6.5, 13)]:
        s.append(f'<text x="{sx(0)-6}" y="{sy(v)+d}" text-anchor="end" class="tk">{str(v).replace(".", ",")}</text>')
    for v in [30, 40]: s.append(f'<text x="{sx(v)}" y="{sy(0)+16}" text-anchor="middle" class="tk">{v}</text>')

def sup(s, sx, sy):
    s.append(f'<line x1="{sx(0)}" y1="{sy(2)}" x2="{sx(125)}" y2="{sy(3)}" class="c2"/><line x1="{sx(125)}" y1="{sy(3)}" x2="{sx(500)}" y2="{sy(3750/1125)}" class="c2"/><text x="{sx(495)}" y="{sy(3750/1125)-8}" text-anchor="end" class="tx c2t">S</text>')
    s.append(f'<text x="{sx(6)}" y="{sy(2.72)}" class="tx c2t">только A</text><text x="{sx(250)}" y="{sy(3.05)+22}" class="tx c2t">A + B</text>')
    s.append(f'<line x1="{sx(0)}" y1="{sy(3.625)}" x2="{sx(500)}" y2="{sy(1.125)}" class="c1"/><text x="{sx(330)}" y="{sy(2.2)}" class="tx c1t">D: Q = 725 − 200p</text>')
    s.append(f'<line x1="{sx(125)}" y1="{sy(3)}" x2="{sx(125)}" y2="{sy(0)}" class="gd"/><line x1="{sx(0)}" y1="{sy(3)}" x2="{sx(125)}" y2="{sy(3)}" class="gd"/><circle cx="{sx(125)}" cy="{sy(3)}" r="5" class="pt"/>')
    for v in [2, 3]: s.append(f'<text x="{sx(0)-6}" y="{sy(v)+4}" text-anchor="end" class="tk">{v}</text>')
    s.append(f'<text x="{sx(125)}" y="{sy(0)+16}" text-anchor="middle" class="tk">125</text>')

body = body.replace('SVG_TAX', chart(560, 320, 82, 16, 'Q', 'p', tax))
body = body.replace('SVG_SUP', chart(560, 300, 520, 4.2, 'Q', 'p', sup))
book = sys.argv[1] if len(sys.argv) > 1 else 'https://claude.ai/artifact/2Rq2eAxitV1UKstwsqryNL'
semu = sys.argv[2] if len(sys.argv) > 2 else 'https://claude.ai/artifact/Bcq7T8Dx5WLATaV4PEABAH'
out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(D, 'exam2.html')
ex1 = sys.argv[4] if len(sys.argv) > 4 else 'https://claude.ai/artifact/AaZpNfEcPbSnycosd2HGgc'
body = body.replace('EX1_URL', ex1).replace('BOOK_URL', book).replace('SEM_URL', semu)
render(body, 'Микроэкономика: экзамен, два варианта — разбор', 'Разбор двух вариантов экзамена по микроэкономике: верно/неверно, ГПВ, оптимум потребителя Кобба-Дугласа, потоварный налог и эластичность спроса, прибыль фирмы с убывающими MC, рыночное предложение фирм двух типов, монополистическая конкуренция с N фирмами, подоходный налог на рынке труда. Условия, решения по шагам, графики, ловушки и краткие ответы.', out)
