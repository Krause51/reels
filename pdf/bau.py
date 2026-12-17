import os
import json, sys, html
from weasyprint import HTML

F = '/home/claude/fonts/'
EB = F + 'fontsource-eb-garamond-5.3.1/files/eb-garamond-'
DV = F + 'fontsource-noto-serif-devanagari-5.3.1/files/noto-serif-devanagari-'
AR = F + 'fontsource-noto-naskh-arabic-5.3.1/files/noto-naskh-arabic-'

def ff(fam, path, style='normal'):
    return "@font-face{font-family:'%s';src:url('file://%s');font-style:%s;font-weight:400}\n" % (fam, path, style)

M = F + 'm/'
FONTS = ff('EBG', M + 'eb-normal.ttf') + ff('EBG', M + 'eb-italic.ttf', 'italic') + ff('NSD', M + 'dv.ttf') + ff('NNA', M + 'ar.ttf')

BIB = {'de': 'Bibliothek', 'en': 'Library', 'fr': 'Bibliothèque', 'pt': 'Biblioteca', 'es': 'Biblioteca', 'it': 'Biblioteca',
       'nl': 'Bibliotheek', 'ja': '書庫', 'zh': '书库', 'hi': 'पुस्तकालय', 'ar': 'المكتبة', 'ru': 'Библиотека'}
INH = {'de': 'Inhalt', 'en': 'Contents', 'fr': 'Sommaire', 'pt': 'Índice', 'es': 'Índice', 'it': 'Indice', 'nl': 'Inhoud',
       'ja': '目次', 'zh': '目录', 'hi': 'अनुक्रमणिका', 'ar': 'المحتويات', 'ru': 'Содержание'}
NAME = {'ja': 'バスティアン・アウエ', 'zh': '巴斯蒂安·奥埃', 'hi': 'बास्टियन आउए', 'ar': 'باستيان آوه', 'ru': 'Бастиан Ауэ'}

def bau(l, texte, out, band=None):
    fam = {'ja': "'Noto Serif CJK JP'", 'zh': "'Noto Serif CJK SC'", 'hi': "'NSD','EBG'", 'ar': "'NNA','EBG'"}.get(l, "'EBG'")
    cjk = l in ('ja', 'zh')
    rtl = l == 'ar'
    gr = {'ja': '9.6pt', 'zh': '9.8pt', 'hi': '10pt', 'ar': '11pt'}.get(l, '10.8pt')
    lh = {'ja': '1.85', 'zh': '1.85', 'hi': '1.75', 'ar': '1.9'}.get(l, '1.5')
    it = 'normal' if (cjk or l in ('hi', 'ar')) else 'italic'
    sp = '0' if (cjk or l in ('hi', 'ar')) else '.32em'
    css = FONTS + """
@page{size:%(gr_)s;margin:22mm 20mm 24mm 20mm;
 @bottom-center{content:counter(page,decimal);font-family:'EBG';font-size:8pt;color:#000;margin-top:6mm}}
@page :right{margin-left:24mm;margin-right:17mm}@page :left{margin-left:17mm;margin-right:24mm}
@page leer{@bottom-center{content:none}}
html{font-family:%(fam)s;font-size:%(gr)s;line-height:%(lh)s;color:#000;hyphens:auto;-weasy-hyphens:auto}
body{margin:0}
.titel{page:leer;page-break-after:always;height:166mm;display:flex;flex-direction:column;justify-content:center;text-align:center}
.titel .n{font-size:8pt;letter-spacing:%(sp)s;text-transform:uppercase}
.titel .l{width:14mm;border-top:.4pt solid #000;margin:7mm auto}
.titel .b{font-size:20pt;letter-spacing:.04em;line-height:1.3}
.titel .bd{font-size:8pt;letter-spacing:.32em;margin-top:5mm}
.titel .w{position:absolute;bottom:0;left:0;right:0;font-size:7.5pt;letter-spacing:.2em;font-family:'EBG'}
.inh{page:leer;page-break-after:always}
.inh h2{font-weight:400;font-size:8pt;letter-spacing:%(sp)s;text-transform:uppercase;text-align:center;margin:0 0 9mm}
.inh ol{list-style:none;margin:0;padding:0;font-size:.86em;line-height:1.45}
.inh li{margin:0 0 .25em}
.inh a{color:#000;text-decoration:none;display:block}
.inh a::after{content:leader(' ') target-counter(attr(href),page);font-size:.92em}
.t{page-break-before:always}
.t h1{font-weight:400;font-size:1.55em;line-height:1.3;text-align:center;margin:26mm 0 0;letter-spacing:.01em;
 string-set:k content()}
.t .u{text-align:center;font-style:%(it)s;margin:.6em 0 0;font-size:.95em}
.t .l{width:10mm;border-top:.4pt solid #000;margin:8mm auto 9mm}
.t p{margin:0;text-align:justify;text-indent:1.3em;orphans:3;widows:3}
.t .l+p,.t h3+p{text-indent:0}
.t h3{font-weight:400;font-size:.78em;letter-spacing:%(sp)s;text-transform:uppercase;text-align:center;margin:1.6em 0 1em}
""" % dict(fam=fam, gr=gr, lh=lh, it=it, sp=sp, gr_=os.environ.get('BA_SIZE','148mm 210mm'))
    if cjk:
        css += ".t p{text-indent:2em;text-align:justify}.t .l+p{text-indent:2em}"
    if rtl:
        css += ".t p{text-indent:0;margin-bottom:.55em}"
    e = html.escape
    name = NAME.get(l, 'Bastian Aue')
    h = ['<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8"><title>%s – %s</title><style>%s</style></head><body>'
         % (l, 'rtl' if rtl else 'ltr', e(name), e(BIB[l]), css)]
    h.append('<section class="titel"><div class="n">%s</div><div class="l"></div><div class="b">%s</div>%s%s</section>' % (e(name), e(BIB[l]), ('<div class="bd">%s</div>' % band) if band else '', '' if os.environ.get('BA_NOWEB') else '<div class="w">bastianaue.com</div>'))
    h.append('<section class="inh"><h2>%s</h2><ol>' % e(INH[l]))
    for i, t in enumerate(texte):
        h.append('<li><a href="#t%d">%s</a></li>' % (i, e(t['titel'])))
    h.append('</ol></section>')
    for i, t in enumerate(texte):
        h.append('<section class="t" id="t%d"><h1>%s</h1>' % (i, e(t['titel'])))
        if t.get('unter'):
            h.append('<div class="u">%s</div>' % e(t['unter']))
        h.append('<div class="l"></div>')
        for k, v in t['teile']:
            h.append(('<h3>%s</h3>' if k == 'h' else '<p>%s</p>') % e(v))
        h.append('</section>')
    h.append('</body></html>')
    HTML(string=''.join(h)).write_pdf(out, pdf_tags=False)

if __name__ == '__main__':
    d = json.load(open(''+__import__('os').environ.get('BA_JSON','/mnt/user-data/uploads/Downloads/ba-bibliothek-texte.json')+''))
    l = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else None
    tx = d[l][:n] if n else d[l]
    if len(sys.argv) > 4:
        a, b = map(int, sys.argv[4].split(':')); bau(l, d[l][a:b], sys.argv[3], sys.argv[5])
    else:
        bau(l, tx, sys.argv[3] if len(sys.argv) > 3 else '/home/claude/pdf/out/%s.pdf' % l)
