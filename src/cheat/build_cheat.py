import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'exam'))
from common import render
semhtml = open(os.path.join(D, '..', '..', 'seminars.html')).read()
num = dict(re.findall(r'<article[^>]*id="(s\d+-\d+)"[^>]*>\s*<header><span class="no">(?:Задача|Вопрос) (\d+)', semhtml))
body = open(os.path.join(D, 'body.html')).read()
def lab(m):
    cid, txt = m.group(1), m.group(2)
    sem = cid[1:3].lstrip('0'); sem = '9–10' if sem == '9' else sem
    n = num[cid]
    if '…' in txt: n = n + '–4'
    p = re.search(r'\(.*\)', txt)
    return f'<a href="SEM_URL#{cid}" target="_blank" rel="noopener">ДЗ {sem} №{n}' + (' ' + p.group(0) if p else '') + '</a>'
body = re.sub(r'<a href="SEM_URL#(s\d+-\d+)" target="_blank" rel="noopener">([^<]*)</a>', lab, body)
book = sys.argv[1] if len(sys.argv) > 1 else 'https://claude.ai/artifact/2Rq2eAxitV1UKstwsqryNL'
semu = sys.argv[2] if len(sys.argv) > 2 else 'https://claude.ai/artifact/Bcq7T8Dx5WLATaV4PEABAH'
out = sys.argv[3] if len(sys.argv) > 3 else os.path.join(D, 'cheat.html')
ex1 = sys.argv[4] if len(sys.argv) > 4 else 'https://claude.ai/artifact/AaZpNfEcPbSnycosd2HGgc'
ex2 = sys.argv[5] if len(sys.argv) > 5 else 'https://claude.ai/artifact/NrjjfRnoHJXiHyLHSJ7NFW'
body = body.replace('BOOK_URL', book).replace('SEM_URL', semu).replace('EX1_URL', ex1).replace('EX2_URL', ex2)
render(body, 'Микроэкономика: шпаргалка с алгоритмами решения задач', 'Шпаргалка по микроэкономике: пошаговые алгоритмы решения всех типов задач курса — альтернативные издержки, ГПВ, рыночный спрос, равновесие и излишки, потоварный налог, эластичность, оптимум потребителя, эффекты дохода и замещения, издержки, совершенная конкуренция, монополия, ценовая дискриминация, монополистическая конкуренция, теория игр, Курно, рынок труда, NPV. Признаки задачи, шаги, ловушки и ссылки на примеры.', out)
