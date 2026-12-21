import re, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sem = open(os.path.join(D, '..', '..', 'seminars.html')).read()
style = re.search(r'<style>(.*?)</style>', sem, re.S).group(1)
stackjs = re.search(r'(<script>new MutationObserver.*?</script>)', sem, re.S).group(1)
katex = '\n'.join(l for l in sem.split('\n') if 'KaTeX' in l and '<script' in l)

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

def render(body, title, desc, out):
    page = f'''<!DOCTYPE html>
    <html lang="ru">
    <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title}</title>
    <meta name="claude:search" content="{desc}">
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
    