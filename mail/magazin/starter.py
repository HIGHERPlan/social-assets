import glob,hashlib
from magazin2 import *
C=('starter-info','2027-01-02')
def haken(l):
    z=''.join(f'<tr><td valign="top" width="34" style="width:34px;{S}font-size:20px;line-height:27px;font-weight:700;color:{TIEF};padding:0 0 15px 0;">&#10003;</td><td valign="top" style="{S}font-size:17px;line-height:27px;color:{INK};padding:0 0 15px 0;">{a}</td></tr>' for a in l)
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{z}</table>'
def tarif(n,p,x,letzte=False,stark=False):
    return f'<tr><td style="padding:22px 0;{"" if letzte else "border-bottom:1px solid #ddd6d0;"}"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="{G}font-size:27px;line-height:33px;color:{INK};{"font-style:italic;" if stark else ""}">{n}</td><td align="right" style="{G}font-size:27px;line-height:33px;color:{TIEF if stark else INK};white-space:nowrap;">{p}</td></tr></table><div style="{S}font-size:17px;line-height:27px;color:{TXT};padding-top:8px;">{x}</div></td></tr>'
H=seite('Ihr habt gefragt. Wir haben zugehört.','Zwischen kostenlos und Pro gibt es jetzt etwas Neues.',['Neuigkeit','2. Januar 2027',VON],
 sec(h1('Ihr habt gefragt. Wir haben '+k('zugehört.'))
  +t('Gibt es eigentlich auch etwas zwischen kostenlos und Pro?')
  +t('Gute Frage. Wer gerade mit seiner Idee anfängt, braucht noch keine zehn Kurse. Die Website soll trotzdem ordentlich aussehen, der erste Kurs soll sich verkaufen lassen, und am Monatsende soll noch etwas übrig sein.')
  +t('Deshalb gibt es ab jetzt einen neuen Tarif. Er heißt Starter.',0),'34px 44px 42px 44px')
 +sec(rub('Ab jetzt buchbar')
  +f'<div style="{G}font-size:38px;line-height:44px;letter-spacing:-0.6px;color:{INK};">Starter</div>'
  +f'<div class="preis" style="{G}font-size:128px;line-height:130px;letter-spacing:-5px;color:{PINK};white-space:nowrap;">29 €</div>'
  +t('<strong>im Monat, inklusive Mehrwertsteuer, jederzeit kündbar.</strong> Oder 290 € für ein Jahr, dann sind zwei Monate geschenkt. Danach geht es mit 29 € im Monat weiter, monatlich kündbar.',28,INK)
  +haken(['Alles, was kostenlos schon dabei ist, auch bis zu zehn Klienten und drei Übungsgespräche mit Mika','Dein komplettes Business-System: Positionierung, Website, Freebie, Funnel und Angebots-Mappe. Du kannst laufend daran weiterbauen.','Bis zu zwei Kurse selbst verkaufen, ohne Plattformgebühr','Fünf Stunden Video für deine Kurse','Alle Downloads, ohne Studio-Wasserzeichen'])+'<div style="height:13px;line-height:13px;font-size:0;">&nbsp;</div>'+knopf('Starter ansehen',url('/pricing',*C))+'<div style="height:20px;line-height:20px;font-size:0;">&nbsp;</div>'+t('Du hast schon ein Konto? Tippe auf der Preisseite auf „Mit Starter anfangen“ und wähle danach oben „Anmelden“.',0),'42px 44px 46px 44px',ROSA)
 +sec(rub('Kurz sortiert')+h2('Was passt gerade zu dir?',mb=4)
  +'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
  +tarif('Kostenlos','0 €','Du willst erst mal sehen, was aus deiner Idee wird. Positionierung, Website und Freebie sind schon dabei.')
  +tarif('Starter','29 €','Du willst loslegen und deinen ersten Kurs verkaufen.',stark=True)
  +tarif('Pro','69 €','Du arbeitest schon mit Klienten. Mit bis zu zehn Kursen, Mitgliedschaften, Terminen in deinem Google Kalender und mehr als zehn Klienten.',letzte=True)
  +'</table>','44px 44px 26px 44px')
 +f'<tr><td style="background:#0b0b0d;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
 +sec(rub('Noch unsicher?',PINK)+h2('Erst mal nur ausprobieren '+k('geht auch.'),'#ffffff',18)
  +t('Kostenlos anfangen kannst du weiterhin, ohne Karte und ohne Abo. Wenn du dann dein ganzes System haben willst, wechselst du zu Starter.',16,'#dedbe2')
  +f'<a href="{url("/",*C)}" style="{S}font-size:17px;line-height:26px;font-weight:700;color:#ffffff;border-bottom:2px solid {PINK};">Kostenlos anfangen</a>','42px 44px 46px 44px')+'</table></td></tr>'
 +sec(unter(),'38px 44px 44px 44px')).replace('<div style="padding-top:8px;">Foto mit KI erstellt</div>','').replace('.cap{','.preis{font-size:112px!important;line-height:116px!important;}.cap{')
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    f='starter-2027-01-02'; open(f+'.html','w').write(H); print(hashlib.sha256(H.encode()).hexdigest())
    ff=''.join(f"@font-face{{font-family:Georgia;font-style:{s};src:url(f/package/files/gelasio-latin-400-{s}.woff2);}}" for s in ('normal','italic'))
    open('p.html','w').write(H.replace('<style>','<style>'+ff,1))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]); sh=[]
        for w,s in ((390,1.5),(720,1.5)):
            g=b.new_page(viewport={'width':w,'height':800},device_scale_factor=s); g.goto('file:///home/claude/mails/mag2/p.html'); g.wait_for_timeout(500); print(g.evaluate('document.documentElement.scrollWidth')); g.screenshot(path=f's{w}.png',full_page=True); sh.append(Image.open(f's{w}.png').convert('RGB'))
    c=Image.new('RGB',(sum(x.width for x in sh)+30,max(x.height for x in sh)),(205,200,196)); c.paste(sh[1],(0,0)); c.paste(sh[0],(sh[1].width+30,0)); c.save('Neuigkeit Starter 29 Euro.png')
