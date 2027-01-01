import glob,hashlib
from magazin2 import *
D='2027-01-14'; I=R+f'magazin/{D}/'; C=('reichlich-ideen',D)
b3=lambda f,a,c:f'<td valign="top" width="33%" style="padding:0 5px;"><img src="{I}{f}.jpg" width="164" alt="{a}" style="display:block;width:100%;height:auto;border:0;"><div class="cap" style="{G}font-style:italic;font-size:16px;line-height:22px;color:{INK};padding-top:12px;">{c}</div></td>'
H=seite('„Und was kostet das?“','Und dann wird es still. Drei Sekunden, gefühlt ein halber Nachmittag.',['Ausgabe 4','14. Januar 2027',VON],
 bild(I+'titel.jpg','Zwei Menschen lachen im Café über einen kleinen Zettel')
 +sec(rub('Die Geschichte')+h1('„Und was '+k('kostet')+' das?“')
  +t('Das Gespräch läuft gut. Ihr habt gelacht, dein Gegenüber hat dreimal „genau!“ gesagt, und dann kommt die Frage nach dem Preis. Du nennst deine Zahl, und es wird still. Drei Sekunden vielleicht, gefühlt ein halber Nachmittag.')
  +t('Weil du die Stille nicht aushältst, hörst du dich sagen: „Aber da lässt sich auch was machen.“ Und schon hast du einen Rabatt gegeben, um den niemand gebeten hat. Die andere Person hat vermutlich nur kurz nachgedacht.')
  +t('Heute geht es darum, wie du auf eine Zahl kommst, die du gelassen aussprechen kannst. Und was du machst, wenn es danach still wird.',0))
 +LINIE
 +sec(rub('Der Blick')+h2('Dasselbe Können, drei verschiedene Preise.',mb=0),'36px 44px 24px 44px')
 +'<tr><td class="pad" style="padding:0 39px 44px 39px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
 +b3('surf','Surfunterricht in der Abendsonne','Zu zweit: ein fester Preis für den ganzen Weg.')+b3('yoga','Eine Yogagruppe über den Dächern von Lissabon','In der Gruppe: weniger pro Person, mehr Austausch.')+b3('kurs','Eine Frau nimmt an einem Mikrofon einen Kurs auf','Als Kurs: einmal aufgenommen, oft verkauft.')+'</tr></table></td></tr>'
 +sec(rub('Der Handgriff, 15 Minuten')+h2('Rechne einmal aus, was eine Stunde mindestens kosten muss.',mb=26)
  +schritte([('Was muss im Monat reinkommen?','Das, was du zum Leben brauchst, plus deine Kosten, Steuern und Abgaben. Nimm eine ehrliche Zahl. Die Wunschzahl darfst du danebenschreiben.'),
   ('Wie viele Stunden arbeitest du direkt mit Kunden?','Mails, Buchhaltung und Vorbereitung zählen hier nicht mit. Es sind meistens weniger Stunden, als man denkt.'),
   ('Teil die erste Zahl durch die zweite.','Das ist deine Untergrenze. Liegst du darunter, trägt sich deine Arbeit auf Dauer nicht. Nach oben ist Platz.')])
  +karte([('Ein Rechenbeispiel','4.500 Euro im Monat, geteilt durch 45 Kundenstunden, macht mindestens 100 Euro pro Stunde.'),('Und als Paket','8 Termine, mit Vorbereitung zusammen 12 Stunden. Die Untergrenze liegt dann bei 1.200 Euro.')])
  +t('<strong>Ein Tipp dazu:</strong> Nenn im Gespräch den Preis fürs Paket und lass die Stundenrechnung zu Hause. Dann redet ihr darüber, wo jemand am Ende steht, und niemand zählt Minuten.',18)
  +t('Studio Pro schlägt dir zu deiner Positionierung auch einen Preis vor. Leg ihn neben deine Rechnung und pass ihn an, bis er sich richtig anfühlt.',24)
  +knopf('Mein Angebot ausarbeiten',url('/',*C)),'42px 44px 46px 44px',ROSA)
 +sec(rub('Kurz nachgefragt')+h2('„Und was sage ich, wenn es still wird?“')
  +t('Erst mal nichts. Nenn den Preis, sag dazu, was enthalten ist, und trink dann einen Schluck Wasser. Das klingt albern, aber mit Wasser im Mund kann man keinen Rabatt anbieten.')
  +t('<strong>Kommt „Das ist viel“,</strong> frag freundlich zurück: „Im Vergleich wozu?“ Dann weißt du, worum es wirklich geht.')
  +t('<strong>Kommt „Das passt gerade nicht“,</strong> geht es oft um den Zeitpunkt. Vereinbart einfach, wann ihr wieder sprecht.')
  +t('<strong>Lieber nicht sagen:</strong> „Das ist natürlich verhandelbar.“ Und auch die lange Erklärung, warum du so viel kostest, hilft selten.',0),'42px 44px 46px 44px')
 +sec(rub('Neu im Studio',PINK)+h2('Manches verkauft sich besser '+k('jeden Monat.'),'#ffffff',18)+t('Wenn deine Kunden dich länger brauchen als einen Kurs lang, kannst du ihnen in Studio Pro jetzt auch eine Mitgliedschaft anbieten. Sie zahlen monatlich und haben Zugang zu deinen Kursen, solange sie dabei sind.',16,'#dedbe2')
  +f'<a href="{url("/dein-studio",*C)}" style="{S}font-size:17px;line-height:26px;font-weight:700;color:#ffffff;border-bottom:2px solid {PINK};">Mitgliedschaften ansehen</a>','42px 44px 46px 44px','#0b0b0d')
 +sec(rub('Zum Mitnehmen')+h2('Sag deinen Preis heute zehnmal laut.')
  +t('Im Auto, unter der Dusche, dem Hund. Nur die Zahl, ohne „eigentlich“ und ohne „so ungefähr“. Beim zehnten Mal klingt sie wie etwas ganz Normales, und genau so soll sie im Gespräch auch klingen.',0),'44px 44px 44px 44px')
 +LINIE
 +sec(rub('Nächsten Donnerstag')+f'<div style="{G}font-size:25px;line-height:34px;color:{INK};padding-bottom:26px;">„Das ist mir zu teuer.“ Vier Dinge, die der Satz bedeuten kann, und bei welchem du lieber loslässt.</div>'+unter(),'34px 44px 44px 44px'),'Fotos')
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    f=f'ri-{D}'; open(f+'.html','w').write(H); print(len(H),hashlib.sha256(H.encode()).hexdigest())
    ff=''.join(f"@font-face{{font-family:Georgia;font-style:{s};src:url(f/package/files/gelasio-latin-400-{s}.woff2);}}" for s in ('normal','italic'))
    open('p.html','w').write(H.replace(I,'0114/').replace('<style>','<style>'+ff,1))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]); g=b.new_page(viewport={'width':390,'height':800},device_scale_factor=1.5); g.goto('file:///home/claude/mails/mag2/p.html'); g.wait_for_timeout(500); print(g.evaluate('document.documentElement.scrollWidth')); g.screenshot(path=f+'.png',full_page=True)
    a=Image.open(f+'.png').convert('RGB'); h=a.height//3+1; c=Image.new('RGB',(a.width*3+60,h),(205,200,196))
    for i in range(3): c.paste(a.crop((0,i*h,a.width,min(a.height,(i+1)*h))),(i*(a.width+30),0))
    c.save('Magazin 14 Januar.png')
