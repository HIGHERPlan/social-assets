"""Willkommensmails W1-W4 im Magazin-Look. Texte kommen aus bau.py (M)."""
import glob,os,re
src=open('/home/claude/mails/neu/bau.py').read(); ns={}; exec(src[:src.index('def html(')],ns); M=ns['M']
S="font-family:Helvetica,Arial,sans-serif;"; G="font-family:Georgia,'Times New Roman',serif;"; INK='#16141a'; PINK='#FC2A82'; PAP='#fbf8f5'
RAW='https://raw.githubusercontent.com/HIGHERPlan/social-assets/main/mail/aufbau-2027/'
css=re.search(r'<style>.*?</style>',open('magazin.html').read(),re.S).group(0)
t=lambda s,mb=20,c='#2a272e':f'<p class="t" style="margin:0 0 {mb}px 0;{S}font-size:17px;line-height:28px;color:{c};">{s}</p>'
rub=lambda s,c=PINK:f'<div style="{S}font-size:14px;line-height:20px;font-weight:700;color:{c};padding-bottom:12px;">{s}</div>'
cell=f'padding-top:10px;{S}font-size:13px;line-height:18px;color:{INK};'
def bau(i,m,img):
    h=m['h']; n,r=m['wer']
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{m['betreff']}</title>{css}</head>
<body style="margin:0;padding:0;background:#ece6e1;"><div style="display:none;max-height:0;overflow:hidden;">{m['pre']}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#ece6e1;"><tr><td align="center">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{PAP};">
<tr><td class="pad" align="center" style="padding:30px 44px 0 44px;"><div class="mast" style="{G}font-size:72px;line-height:74px;letter-spacing:-2.5px;color:{INK};white-space:nowrap;">Reichlich <span style="font-style:italic;color:{PINK};">Ideen</span></div></td></tr>
<tr><td class="pad" style="padding:18px 44px 20px 44px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid {INK};"><tr><td style="{cell}">Willkommen, {i} von 4</td><td align="right" style="{cell}">von <strong>studio<span style="color:{PINK};">pro</span></strong></td></tr></table></td></tr>
<tr><td style="font-size:0;line-height:0;"><img src="{img}" width="600" alt="{m['alt']}" style="display:block;width:100%;height:auto;border:0;"></td></tr>
<tr><td class="pad" style="padding:36px 44px 24px 44px;"><h1 class="h1" style="margin:0 0 24px 0;{G}font-size:54px;line-height:58px;font-weight:400;letter-spacing:-1.4px;color:{INK};">{h[0]}<span style="font-style:italic;color:{PINK};">{h[1]}</span>{h[2]}</h1>{''.join(t(x) for x in m['text'])}{f'<div style="{G}font-size:25px;line-height:33px;color:{INK};padding:4px 0 12px 0;">{m["kern"]}</div>' if m['kern'] else ''}</td></tr>
<tr><td class="pad" style="background:{PINK};padding:40px 44px 44px 44px;">{rub(m['kl'],INK)}<div class="q" style="{G}font-style:italic;font-size:36px;line-height:48px;color:{INK};padding-bottom:22px;">{m['karte']}</div>{''.join(t(x,18 if k<len(m['nach'])-1 else 26,INK) for k,x in enumerate(m['nach']))}
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td style="background:{INK};border-radius:999px;"><a href="{m['link']}" style="display:inline-block;padding:18px 34px;{S}font-size:17px;font-weight:700;color:#ffffff;">{m['knopf']}</a></td></tr></table></td></tr>
<tr><td class="pad" style="padding:38px 44px 44px 44px;">{t('Reichlich Ideen,',0)}<div style="{G}font-style:italic;font-size:22px;line-height:30px;color:{INK};padding-bottom:26px;">{n}, {r}</div>{t('P.S. '+m['ps'],0,'#5c5961')}</td></tr>
<tr><td style="background:#0b0b0d;padding:26px 44px;{S}font-size:12px;line-height:20px;color:#9a97a0;text-align:center;"><a href="https://pro.systhetiq.com/impressum" style="color:#c9c7cc;">Impressum</a> &nbsp;·&nbsp; <a href="https://pro.systhetiq.com/datenschutz" style="color:#c9c7cc;">Datenschutz</a> &nbsp;·&nbsp; <a href="{{{{ unsubscribe }}}}" style="color:#c9c7cc;">Abmelden</a><div style="padding-top:8px;">Foto mit KI erstellt</div></td></tr>
</table></td></tr></table></body></html>'''
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    ff=''.join(f"@font-face{{font-family:Georgia;font-style:{s};src:url(f/package/files/gelasio-latin-400-{s}.woff2);}}" for s in ('normal','italic')); shots=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
        for i in range(1,5):
            k=f'w{i}'; open(k+'.html','w').write(bau(i,M[k],RAW+k+'.jpg'))
            open('p.html','w').write(bau(i,M[k],f'../neu/{k}.jpg').replace('<style>','<style>'+ff,1))
            g=b.new_page(viewport={'width':390,'height':800},device_scale_factor=1.5); g.goto('file:///home/claude/mails/magazin/p.html'); g.wait_for_timeout(400); g.screenshot(path=k+'.png',full_page=True); shots.append(Image.open(k+'.png').convert('RGB'))
        b.close()
    c=Image.new('RGB',(sum(s.width for s in shots)+90,max(s.height for s in shots)),(205,200,196)); x=0
    for s in shots: c.paste(s,(x,0)); x+=s.width+30
    c.save('willkommen.png')
