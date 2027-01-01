"""Standard-Aufbau Studio-Pro-Mails: Moment -> Bild -> Mitmachen -> ein Knopf."""
import glob
from PIL import Image
from playwright.sync_api import sync_playwright
RAW='https://raw.githubusercontent.com/HIGHERPlan/social-assets/main/mail/aufbau-2027/'
B='/home/claude/welt/bilder/'; F='font-family:Helvetica,Arial,sans-serif;'; G="font-family:Georgia,'Times New Roman',serif;font-style:italic;"
line=lambda n:'<span style="border-bottom:3px solid #0b0b0d;">'+'&nbsp;'*n+'</span>'
p=lambda t,mb=22:f'<p class="t" style="margin:0 0 {mb}px 0;{F}font-size:19px;line-height:31px;color:#1d1d20;">{t}</p>'
TIMA=DENNIS=('Dein Team von Studio Pro','')
def url(pfad,camp,cont): return f'https://pro.systhetiq.com{pfad}?utm_source=brevo&utm_medium=email&utm_campaign={camp}&utm_content={cont}'
SATZ=f'Ich helfe {line(12)} dabei, {line(16)}.'
M={
'ri-2027-01-07':dict(bild='welt-15-nairobi-feierabend.jpg',top=.13,alt='Eine Frau am Abend, in Gedanken, das Laptop halb zugeklappt',
 betreff='„Und davon willst du leben?“',pre='Meistens beim Abendessen. Meistens gar nicht böse gemeint.',h=('„Und davon<br>willst du ','leben?','“'),
 text=['Ein Satz. Meistens beim Abendessen, meistens gar nicht böse gemeint.','Und danach erzählst du niemandem mehr von deiner Idee.','Sie ist trotzdem noch da. Unter der Dusche. Auf dem Heimweg. Vielleicht auch jetzt, an einem Donnerstagabend, eine Woche nach Neujahr.'],
 kern='Deine Idee ist nicht zu klein. Ihr fehlt nur eine Antwort auf diese Frage.',kl='Die Antwort fängt so an:',karte=SATZ,
 nach=['Zwei Lücken. Mehr brauchst du heute nicht. Kein Logo, keinen Fünfjahresplan.','Füll sie aus, und Studio Pro macht daraus deine Positionierung und deine erste Website. Kostenlos.'],
 knopf='Meinen Satz aufschreiben',link=url('/','reichlich-ideen','2027-01-07'),schluss='Und wenn dich das nächste Mal jemand fragt, hast du etwas zum Zeigen.',wer=DENNIS,ps='Nächsten Donnerstag: der Moment, in dem du deinen Preis sagst und es kurz still wird.'),
'w1':dict(bild='welt-n-newyork.png',top=.12,alt='Eine junge Frau mit dem Handy in der Hand zeigt jemandem den Weg',
 betreff='Steht sie in deinen Notizen?',pre='Gleich unter dem WLAN-Passwort der letzten Ferienwohnung.',h=('Steht sie<br>in deinen ','Notizen?',''),
 text=['Bei vielen liegt die Geschäftsidee im Handy, irgendwo zwischen der Einkaufsliste und dem WLAN-Passwort der letzten Ferienwohnung.','Du hast dir unser E-Book geholt, also gibt es bei dir vermutlich auch so eine Notiz. Vielleicht ist sie schon drei Jahre alt. Das macht nichts.'],
 kern='Such sie heute mal raus.',kl='Und dann schreib sie so um:',karte=SATZ,
 nach=['Wenn der Satz holprig klingt, lass ihn holprig. Hauptsache, jemand anderes versteht, worum es geht.','In Studio Pro machst du daraus deine Positionierung und deine erste Website. Das kostet nichts.'],
 knopf='Meine Idee rausholen',link=url('/','ebook-willkommen','w1'),schluss=None,wer=TIMA,ps='Nächste Woche schreiben wir dir, warum so eine Idee abends besser aussieht als morgens.'),
'w2':dict(bild='welt-n-kapstadt.png',top=.14,alt='Zwei Menschen setzen eine junge Pflanze in die Erde, hinter ihnen ein Berg',
 betreff='Abends ist sie glasklar',pre='Um elf auf dem Sofa steht der ganze Plan.',h=('Abends ist<br>sie ','glasklar.',''),
 text=['Um elf auf dem Sofa weißt du genau, wie dein Angebot heißt, was es kostet und wer es kauft. Am nächsten Morgen ist die Milch alle, das Telefon klingelt, und von dem Plan ist noch ein halber Satz übrig.','Wir kennen das gut. Auf dem Weg von der Idee zum ersten Kunden haben wir selbst einiges an Zeit, Geld und Nerven gelassen. Und irgendwo unterwegs kam dann auch noch diese Frage dazu:'],
 kern=None,kl='Vielleicht kennst du sie:',karte='„Wer bin ich, dass mir dafür jemand Geld gibt?“',
 nach=['Du bist jemand, der etwas kann, womit andere sich schwertun. Für den ersten Kunden reicht das.','Fang mit deiner Positionierung an, also damit, wem du hilfst und wobei. Website, Kurs und Kasse kommen danach, alles in Studio Pro.'],
 knopf='Mit der Positionierung anfangen',link=url('/','ebook-willkommen','w2'),schluss=None,wer=DENNIS,ps='Nächste Woche zeigen wir dir unsere alte Tool-Sammlung. Alle mit demselben Passwort.'),
'w3':dict(bild='welt-n-berlin-coachin.png',top=.13,alt='Eine Coachin nimmt in einem hellen Raum ein Kursvideo auf',
 betreff='Wir hatten überall dasselbe Passwort',pre='Bitte nicht nachmachen.',h=('Überall<br>dasselbe ','Passwort.',''),
 text=['Wir hatten eine Plattform für die Kurse, ein Tool für die Termine und dazu noch ein paar andere. Zusammen waren das über 100 Euro im Monat.','Das Passwort war überall dasselbe, weil wir sonst durcheinandergekommen wären. Bitte nicht nachmachen.'],
 kern='Heute liegt das alles an einem Ort, und der heißt Studio Pro.',kl='Falls du über einen Kurs nachdenkst, fang hiermit an:',karte=f'Danach kannst du {line(20)}.',
 nach=['Sobald du diesen Satz zu Ende schreiben kannst, weißt du auch, was in den Kurs gehört und was du weglassen darfst.','Mit Pro legst du den Kurs an und verkaufst ihn über deine eigene Kasse. Wer kauft, landet direkt in deinem Lernbereich.'],
 knopf='Pro ansehen',link=url('/pricing','ebook-willkommen','w3'),schluss=None,wer=DENNIS,ps='Nächste Woche geht es um einen Termin, für den es fünf Mails gebraucht hat.'),
'w4':dict(bild='welt-09-stockholm.jpg',top=.14,alt='Zwei Menschen sitzen mit Kaffee auf einem Sofa und reden',
 betreff='Passt dir Dienstag?',pre='Donnerstag wäre super, ach nein, da ist Elternabend.',h=('Passt dir<br>','Dienstag?',''),
 text=['„Dienstag geht leider nicht, Mittwoch erst ab vier. Donnerstag wäre super, ach nein, da ist Elternabend.“','Nach der fünften Mail steht der Termin. Worum es in dem Gespräch gehen soll, weißt du bis dahin immer noch nicht.'],
 kern='Mit einem Buchungslink sparst du dir das.',kl='Für den Anfang reicht das:',karte='Gib zwei feste Zeitfenster pro Woche frei.',
 nach=['Dann hast du deine Gespräche beisammen und den Rest der Woche Ruhe zum Arbeiten.','Deine Buchungsseite in Studio Pro ist mit deinem Google Kalender verbunden. Wer einen Termin möchte, sieht, wann du frei bist, und trägt sich selbst ein.'],
 knopf='Zu meiner Buchungsseite',link=url('/','ebook-willkommen','w4'),schluss=None,wer=TIMA,ps='Ab jetzt bekommst du jeden Donnerstag „Reichlich Ideen“ von uns.'),
}
def html(k,m,img):
    n,r=m['wer']; h=m['h']
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{m['betreff']}</title>
<style>body{{margin:0;padding:0;}}a{{text-decoration:none;}}@media (max-width:620px){{.wrap{{width:100%!important;}}.pad{{padding-left:26px!important;padding-right:26px!important;}}.h{{font-size:42px!important;line-height:45px!important;}}.s{{font-size:28px!important;line-height:42px!important;}}.t{{font-size:18px!important;line-height:29px!important;}}}}</style></head>
<body style="margin:0;padding:0;background:#f1eeec;"><div style="display:none;max-height:0;overflow:hidden;">{m['pre']}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#f1eeec;"><tr><td align="center">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">
<tr><td class="pad" style="background:#0b0b0d;padding:20px 48px;{F}font-size:19px;font-weight:800;letter-spacing:-0.5px;color:#ffffff;">studio<span style="color:#FC2A82;">pro</span></td></tr>
<tr><td style="font-size:0;line-height:0;background:#0b0b0d;"><img src="{img}" width="600" alt="{m['alt']}" style="display:block;width:100%;height:auto;border:0;"></td></tr>
<tr><td class="pad" style="background:#0b0b0d;padding:42px 48px 46px 48px;"><h1 class="h" style="margin:0;{F}font-size:56px;line-height:59px;letter-spacing:-1.8px;font-weight:800;color:#ffffff;">{h[0]}<span style="{G}font-weight:400;color:#FC2A82;">{h[1]}</span>{h[2]}</h1></td></tr>
<tr><td class="pad" style="padding:44px 48px 14px 48px;">{''.join(p(x) for x in m['text'])}{p('<strong style="color:#0b0b0d;">'+m['kern']+'</strong>',10) if m['kern'] else ''}</td></tr>
<tr><td class="pad" style="padding:20px 48px 34px 48px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="background:#FC2A82;border-radius:22px;padding:34px 32px 38px 32px;"><div style="{F}font-size:15px;line-height:22px;font-weight:700;color:#0b0b0d;padding-bottom:14px;">{m['kl']}</div><div class="s" style="{G}font-size:35px;line-height:50px;color:#0b0b0d;">{m['karte']}</div></td></tr></table></td></tr>
<tr><td class="pad" style="padding:0 48px 48px 48px;">{''.join(p(x,22 if i<len(m['nach'])-1 else 30) for i,x in enumerate(m['nach']))}
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 36px 0;"><tr><td align="center" style="background:#0b0b0d;border-radius:999px;"><a href="{m['link']}" style="display:inline-block;padding:19px 38px;{F}font-size:18px;font-weight:700;color:#ffffff;">{m['knopf']}</a></td></tr></table>
{p(m['schluss'],30) if m['schluss'] else ''}<p class="t" style="margin:0 0 30px 0;{F}font-size:19px;line-height:29px;color:#1d1d20;">Reichlich Ideen,<br><strong style="color:#0b0b0d;">{n}</strong><br><span style="font-size:15px;color:#77747c;">{r}</span></p>
<p style="margin:0;{F}font-size:16px;line-height:25px;color:#5c5961;">P.S. {m['ps']}</p></td></tr>
<tr><td style="background:#0b0b0d;padding:26px 44px;{F}font-size:12px;line-height:20px;color:#8c8a91;text-align:center;"><div style="font-size:15px;font-weight:700;color:#ffffff;padding-bottom:10px;">studio<span style="color:#FC2A82;">pro</span></div>
<a href="https://pro.systhetiq.com/impressum" style="color:#c9c7cc;">Impressum</a> &nbsp;·&nbsp; <a href="https://pro.systhetiq.com/datenschutz" style="color:#c9c7cc;">Datenschutz</a> &nbsp;·&nbsp; <a href="{{{{ unsubscribe }}}}" style="color:#c9c7cc;">Abmelden</a><div style="padding-top:8px;">Bild mit KI erstellt</div></td></tr>
</table></td></tr></table></body></html>'''
ex=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=ex); shots=[]
    for k,m in M.items():
        im=Image.open(B+m['bild']).convert('RGB'); w,h=im.size; ch=int(w*.94); y=min(int(h*m['top']),h-ch)
        im.crop((0,y,w,y+ch)).resize((1200,1128),Image.LANCZOS).save(k+'.jpg',quality=82,optimize=True)
        open(k+'.html','w').write(html(k,m,RAW+k+'.jpg')); open(k+'_prev.html','w').write(html(k,m,k+'.jpg'))
        g=b.new_page(viewport={'width':390,'height':800},device_scale_factor=1.5); g.goto(f'file:///home/claude/mails/neu/{k}_prev.html'); g.wait_for_timeout(300); g.screenshot(path=k+'.png',full_page=True); shots.append(Image.open(k+'.png').convert('RGB')); g.close()
    b.close()
H=max(s.height for s in shots); c=Image.new('RGB',(sum(s.width for s in shots)+30*(len(shots)-1),H),(205,203,201)); x=0
for s in shots: c.paste(s,(x,0)); x+=s.width+30
c.save('alle.png'); print(c.size)
