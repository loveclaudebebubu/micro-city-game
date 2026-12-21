import os, sys
from common import *
body = open(os.path.join(D, 'body.html')).read()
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
ex2 = sys.argv[4] if len(sys.argv) > 4 else 'https://claude.ai/artifact/NrjjfRnoHJXiHyLHSJ7NFW'
body = body.replace('EX2_URL', ex2).replace('BOOK_URL', book).replace('SEM_URL', semu)
render(body, 'Микроэкономика: разбор экзамена, вариант 1', 'Разбор экзаменационного варианта по микроэкономике: 8 заданий на 100 баллов — верно/неверно, граница производственных возможностей, оптимум потребителя Кобба-Дугласа, число фирм на конкурентном рынке такси, монополия и открытие внешней торговли цементом, индекс Лернера, равновесие Нэша, подоходный налог на рынке труда. Условия, решения по шагам с нуля по материалам курса, графики, ловушки и краткие ответы.', out)
