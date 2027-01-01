"""Reichlich Ideen: Newsletter + Willkommensmails aus Bausteinen. Helle Handgriff-Flaeche, echte Anleitung in jeder Mail."""
import glob,re
S="font-family:Helvetica,Arial,sans-serif;"; G="font-family:Georgia,'Times New Roman',serif;"
INK='#16141a'; PINK='#FC2A82'; TIEF='#c9135f'; PAP='#fbf8f5'; ROSA='#fdebf2'; TXT='#2a272e'
R='https://raw.githubusercontent.com/HIGHERPlan/social-assets/main/mail/'
CSS='<style>body{margin:0;padding:0;}a{text-decoration:none;}@media (max-width:620px){.wrap{width:100%!important;}.pad{padding-left:24px!important;padding-right:24px!important;}.mast{font-size:47px!important;line-height:50px!important;}.h1{font-size:41px!important;line-height:45px!important;}.h2{font-size:31px!important;line-height:37px!important;}.q{font-size:27px!important;line-height:37px!important;}.cap{font-size:14px!important;line-height:19px!important;}}</style>'
k=lambda s:f'<span style="font-style:italic;color:{PINK};">{s}</span>'
t=lambda s,mb=20,c=TXT:f'<p style="margin:0 0 {mb}px 0;{S}font-size:17px;line-height:28px;color:{c};">{s}</p>'
rub=lambda s,c=TIEF:f'<div style="{S}font-size:14px;line-height:20px;font-weight:700;color:{c};padding-bottom:12px;">{s}</div>'
h1=lambda s:f'<h1 class="h1" style="margin:0 0 24px 0;{G}font-size:54px;line-height:58px;font-weight:400;letter-spacing:-1.4px;color:{INK};">{s}</h1>'
h2=lambda s,c=INK,mb=20:f'<h2 class="h2" style="margin:0 0 {mb}px 0;{G}font-size:38px;line-height:44px;font-weight:400;letter-spacing:-0.6px;color:{c};">{s}</h2>'
sec=lambda inner,pad='36px 44px 40px 44px',bg=None,al='':f'<tr><td class="pad" {al} style="padding:{pad};{"background:"+bg+";" if bg else ""}">{inner}</td></tr>'
LINIE=sec('<div style="border-top:1px solid #ddd6d0;font-size:0;line-height:0;">&nbsp;</div>','0 44px')
bild=lambda u,a:f'<tr><td style="font-size:0;line-height:0;"><img src="{u}" width="600" alt="{a}" style="display:block;width:100%;height:auto;border:0;"></td></tr>'
knopf=lambda s,u:f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td style="background:{INK};border-radius:999px;"><a href="{u}" style="display:inline-block;padding:18px 34px;{S}font-size:17px;line-height:22px;font-weight:700;color:#ffffff;">{s}</a></td></tr></table>'
luecke=lambda n:f'<span style="border-bottom:2px solid {INK};">'+'&nbsp;'*n+'</span>'
satz=lambda s:f'<div class="q" style="{G}font-style:italic;font-size:32px;line-height:44px;color:{INK};padding:6px 0 26px 0;">{s}</div>'
def schritte(l):
    z=''.join(f'<tr><td valign="top" width="44" style="width:44px;{G}font-size:36px;line-height:36px;color:{PINK};padding:0 0 24px 0;">{i}</td><td valign="top" style="padding:3px 0 24px 0;"><div style="{S}font-size:17px;line-height:25px;font-weight:700;color:{INK};padding-bottom:4px;">{a}</div><div style="{S}font-size:17px;line-height:27px;color:{TXT};">{b}</div></td></tr>' for i,(a,b) in enumerate(l,1))
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{z}</table>'
def karte(l):
    z=''.join(f'<div style="{S}font-size:14px;line-height:20px;font-weight:700;color:{TIEF if i==len(l)-1 else "#6b6670"};padding-bottom:5px;">{a}</div><div style="{G}font-size:20px;line-height:29px;color:{INK};{"padding-bottom:20px;" if i<len(l)-1 else ""}">{b}</div>' for i,(a,b) in enumerate(l))
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 26px 0;"><tr><td style="background:#ffffff;border-radius:14px;padding:24px 24px 26px 24px;">{z}</td></tr></table>'
def unter(ps=None): return t('Reichlich Ideen,',0)+f'<div style="{G}font-style:italic;font-size:22px;line-height:30px;color:{INK};">Dein Team von Studio Pro</div>'+(f'<div style="height:24px;line-height:24px;font-size:0;">&nbsp;</div>'+t('P.S. '+ps,0,'#5c5961') if ps else '')
def url(p,c,i): return f'https://pro.systhetiq.com{p}?utm_source=brevo&utm_medium=email&utm_campaign={c}&utm_content={i}'
def seite(titel,pre,kopf,body,foto='Foto'):
    cell=f'padding-top:10px;{S}font-size:13px;line-height:18px;color:{INK};'
    n=len(kopf); ks=''.join(f'<td {"align=center" if 0<i<n-1 else "align=right" if i==n-1 else ""} style="{cell}">{x}</td>' for i,x in enumerate(kopf))
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titel}</title>{CSS}</head>
<body style="margin:0;padding:0;background:#ece6e1;"><div style="display:none;max-height:0;overflow:hidden;">{pre}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#ece6e1;"><tr><td align="center">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{PAP};">
<tr><td class="pad" align="center" style="padding:30px 44px 0 44px;"><div class="mast" style="{G}font-size:72px;line-height:74px;letter-spacing:-2.5px;color:{INK};white-space:nowrap;">Reichlich {k('Ideen')}</div></td></tr>
<tr><td class="pad" style="padding:18px 44px 20px 44px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid {INK};"><tr>{ks}</tr></table></td></tr>
{body}
<tr><td style="background:#0b0b0d;padding:26px 44px;{S}font-size:12px;line-height:20px;color:#9a97a0;text-align:center;"><a href="https://pro.systhetiq.com/impressum" style="color:#c9c7cc;">Impressum</a> &nbsp;·&nbsp; <a href="https://pro.systhetiq.com/datenschutz" style="color:#c9c7cc;">Datenschutz</a> &nbsp;·&nbsp; <a href="{{{{ unsubscribe }}}}" style="color:#c9c7cc;">Abmelden</a><div style="padding-top:8px;">{foto} mit KI erstellt</div></td></tr>
</table></td></tr></table></body></html>'''
VON=f'von <strong>studio<span style="color:{PINK};">pro</span></strong>'
M={}
# ---------- Ausgabe 3 ----------
I=R+'magazin/2027-01-07/'; C=('reichlich-ideen','2027-01-07')
b3=lambda f,a,c:f'<td valign="top" width="33%" style="padding:0 5px;"><img src="{I}{f}.jpg" width="164" alt="{a}" style="display:block;width:100%;height:auto;border:0;"><div class="cap" style="{G}font-style:italic;font-size:16px;line-height:22px;color:{INK};padding-top:12px;">{c}</div></td>'
M['ri-2027-01-07']=seite('„Und davon willst du leben?“','Fragt der Schwager und nimmt sich noch Kartoffelsalat.',['Ausgabe 3','7. Januar 2027',VON],
 bild(I+'titel.jpg','Eine Frau am Abend, in Gedanken')
 +sec(rub('Die Geschichte')+h1('„Und davon willst du '+k('leben?')+'“')
  +t('Wer mit etwas Eigenem anfängt, bekommt diesen Satz früher oder später zu hören. Meistens von jemandem, der es gut meint. Vom Schwager zum Beispiel, während er sich noch Kartoffelsalat nimmt.')
  +t('Ärgerlich ist, dass einem in dem Moment nichts einfällt. Man murmelt etwas von „mal schauen“, jemand fragt nach dem Nachtisch, und die gute Antwort kommt nachts um halb zwei.')
  +t('Einen Businessplan will der Schwager ja gar nicht sehen. Er hat bloß nicht verstanden, wem du hilfst und wobei. Wenn du ihm das in einem Satz sagen kannst, kommt vielleicht sogar: „Ach, da kenne ich jemanden.“')
  +t('Wie du zu diesem Satz kommst, steht weiter unten. Du brauchst dafür einen Stift und ungefähr zehn Minuten.',0))
 +LINIE
 +sec(rub('Der Blick')+h2('Wonach fragen dich die Leute sowieso schon?',mb=0),'36px 44px 24px 44px')
 +'<tr><td class="pad" style="padding:0 39px 44px 39px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'+b3('brot','Zwei Menschen formen Teig in einer Backstube','„Bringst du wieder dein Brot mit?“')+b3('tanz','Ein Paar tanzt Tango','„Zeigst du uns den Schritt nochmal?“')+b3('reden','Zwei Freundinnen im Gespräch','„Hast du kurz Zeit? Ich muss mal reden.“')+'</tr></table></td></tr>'
 +sec(rub('Der Handgriff, zehn Minuten')+h2('Ein Satz für den Schwager.',mb=26)
  +schritte([('Wem hilfst du?','„Menschen, die sich verändern wollen“ sind fast alle. Bei „Pflegekräfte, die sich nebenbei selbstständig machen“ hat man sofort jemanden vor Augen.'),
   ('Wobei genau?','Nimm die Worte, die deine Leute selbst benutzen. Am Küchentisch sagt keiner „Mir fehlt Selbstwirksamkeit“. Da heißt es „Ich komme zu nichts“.'),
   ('Was ist danach anders?','„Mehr Selbstvertrauen“ kann man schlecht sehen. „Im Gehaltsgespräch die eigene Zahl nennen, ohne sie gleich wieder kleinzureden“ schon.')])
  +karte([('So klingt es oft am Anfang','„Ich begleite Menschen in Veränderungsprozessen.“'),('Und so versteht es der Schwager','„Ich helfe Pflegekräften dabei, sich nebenbei ein zweites Standbein aufzubauen.“')])
  +t('<strong>Der Test:</strong> Lies deinen Satz jemandem vor, für den er gedacht ist. Sagt die Person „Das bin ja ich“, dann passt er. Bei „Klingt gut“ ist er noch zu allgemein.',18)
  +satz(f'Ich helfe {luecke(13)} dabei, {luecke(17)}.')
  +t('Gib deinen Satz in Studio Pro ein und mach daraus eine Positionierung und deine erste Website. Das ist kostenlos.',24)
  +knopf('Meinen Satz aufschreiben',url('/',*C)),'42px 44px 46px 44px',ROSA)
 +sec(rub('Kurz nachgefragt')+h2('„Verliere ich damit nicht alle anderen?“')
  +t('Die Sorge liegt nahe, wenn man sich zum ersten Mal festlegt. Ein klarer Satz hilft aber vor allem den Leuten um dich herum: Sie wissen endlich, wen sie dir schicken können.')
  +t('Und wer sich in dem Problem wiedererkennt, meldet sich auch dann, wenn er nicht genau in deine Beschreibung passt. Du darfst den Satz außerdem jederzeit ändern. Er steht erst mal nur auf einem Zettel.',0),'42px 44px 46px 44px')
 +f'<tr><td style="background:#0b0b0d;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
 +sec(rub('Neu im Studio',PINK)+h2('Mika findet dich '+k('zu teuer.'),'#ffffff',18)+t('Das ist Absicht. Mika ist unser KI-Assistent und spielt zum Üben jemanden aus deiner Zielgruppe. Du redest ganz normal mit deiner Stimme, und hinterher sagt Mika dir, was gut lief und was gefehlt hat.',4,'#dedbe2'),'42px 44px 24px 44px')
 +f'<tr><td style="padding:0 20px;"><img src="{I}mika.jpg" width="560" alt="Mika in Studio Pro: Wie kann ich dir heute helfen?" style="display:block;width:100%;height:auto;border:0;"></td></tr>'
 +sec(t('Drei Übungsgespräche sind kostenlos.',8,'#dedbe2')+f'<a href="{url("/studio/mika",*C)}" style="{S}font-size:17px;line-height:26px;font-weight:700;color:#ffffff;border-bottom:2px solid {PINK};">Mit Mika üben</a>','22px 44px 44px 44px')+'</table></td></tr>'
 +sec(rub('Zum Mitnehmen')+h2('Frag diese Woche drei Leute, wofür sie dich anrufen würden.')
  +t('Eine kurze Nachricht reicht: „Komische Frage, aber: Bei welchem Problem würdest du zuerst mich anrufen?“ Schreib die Antworten wörtlich auf. Mit etwas Glück steht dein Satz schon drin.',0),'44px 44px 44px 44px')
 +LINIE
 +sec(rub('Nächsten Donnerstag')+f'<div style="{G}font-size:25px;line-height:34px;color:{INK};padding-bottom:26px;">Du nennst deinen Preis, und am anderen Ende wird es still. Was du dann sagst, und was lieber nicht.</div>'+unter(),'34px 44px 44px 44px'),'Fotos')
# ---------- Willkommen ----------
A=R+'aufbau-2027/'
def w(i,titel,pre,kopf,alt,text,rubrik,kopf2,steps,card,nach,kn,pfad,ps,satzz=None):
    M[f'w{i}']=seite(titel,pre,[f'Willkommen, {i} von 4',VON],bild(A+f'w{i}.jpg',alt)+sec(h1(kopf)+''.join(t(x) for x in text[:-1])+t(text[-1],0))
     +sec(rub(rubrik)+h2(kopf2,mb=26)+schritte(steps)+karte(card)+(satz(satzz) if satzz else '')+''.join(t(x,18 if j<len(nach)-1 else 24) for j,x in enumerate(nach))+knopf(kn,url(pfad,'ebook-willkommen',f'w{i}')),'42px 44px 46px 44px',ROSA)+sec(unter(ps),'38px 44px 44px 44px'))
w(1,'Steht sie in deinen Notizen?','Gleich unter dem WLAN-Passwort der letzten Ferienwohnung.','Steht sie<br>in deinen '+k('Notizen?'),'Eine junge Frau mit dem Handy in der Hand zeigt jemandem den Weg',
 ['Bei vielen liegt die Geschäftsidee im Handy, irgendwo zwischen der Einkaufsliste und dem WLAN-Passwort der letzten Ferienwohnung.','Du hast dir unser E-Book geholt, also gibt es bei dir vermutlich auch so eine Notiz. Vielleicht ist sie schon drei Jahre alt. Das macht nichts.','Such sie heute mal raus. In zehn Minuten machst du daraus einen Satz, den auch andere verstehen.'],
 'Der Handgriff, zehn Minuten','Aus der Notiz wird ein Satz.',
 [('Schreib die Notiz ab, wie sie dasteht.','Mit Tippfehlern und allem. Verbessern kannst du gleich noch.'),('Streich alles, was deine Methode erklärt.','Ausbildung, Technik, Fachwörter. Das interessiert deine Kunden später, im ersten Moment noch nicht.'),('Schreib dazu, wem es hilft und was danach anders ist.','Je genauer, desto besser. Bei „für alle“ fühlt sich am Ende niemand angesprochen.')],
 [('Die Notiz','„Irgendwas mit Ernährung, Schichtdienst???“'),('Der Satz','„Ich helfe Menschen im Schichtdienst dabei, auch nachts um drei vernünftig zu essen.“')],
 ['Wenn dein Satz noch holprig klingt, lass ihn holprig. In Studio Pro machst du daraus deine Positionierung und deine erste Website. Das kostet nichts.'],
 'Meine Idee rausholen','/','Nächste Woche schreiben wir dir, warum so eine Idee abends besser aussieht als morgens. Und wie du die ersten Gespräche führst.',f'Ich helfe {luecke(13)} dabei, {luecke(17)}.')
w(2,'Abends ist sie glasklar','Um elf auf dem Sofa steht der ganze Plan.','Abends ist<br>sie '+k('glasklar.'),'Zwei Menschen setzen eine junge Pflanze in die Erde, hinter ihnen ein Berg',
 ['Um elf auf dem Sofa weißt du genau, wie dein Angebot heißt, was es kostet und wer es kauft. Am nächsten Morgen ist die Milch alle, das Telefon klingelt, und von dem Plan ist noch ein halber Satz übrig.','Wir kennen das gut. Auf dem Weg von der Idee zum ersten Kunden haben wir selbst einiges an Zeit, Geld und Nerven gelassen. Und irgendwo unterwegs kam dann auch noch die Frage dazu: „Wer bin ich, dass mir dafür jemand Geld gibt?“','Auf dem Sofa lässt sich das nicht klären. In ein paar Gesprächen schon, und die kosten nichts.'],
 'Der Handgriff, eine Stunde','Drei Gespräche, bevor du irgendetwas baust.',
 [('Schreib Namen auf, bis du bei 50 bist.','Frühere Kollegen, Leute aus Kursen, alle, die dich schon mal um Rat gefragt haben. Kaufen muss davon niemand. Viele kennen aber jemanden.'),('Such dir drei aus und schreib ihnen persönlich.','Keine Rundmail. Du willst etwas lernen, und das darf man der Nachricht anmerken. Eine Vorlage steht hier drunter.'),('Hör zu und schreib wörtlich mit.','Welche Worte benutzen sie für ihr Problem? Was haben sie schon versucht? Was wäre anders, wenn es gelöst ist? Daraus entsteht später dein Angebot.')],
 [('Die Nachricht, zum Anpassen','„Hi Sandra, ich baue gerade etwas für Selbstständige in der Pflege auf. Du kennst den Bereich gut. Hättest du 20 Minuten, mir zu erzählen, wo es da am meisten hakt?“')],
 ['Nach den Gesprächen weißt du ziemlich genau, wem du hilfst und wobei. Damit gehst du in Studio Pro und machst daraus deine Positionierung. Website, Kurs und Kasse kommen danach.'],
 'Mit der Positionierung anfangen','/','Nächste Woche zeigen wir dir unsere alte Tool-Sammlung. Alle mit demselben Passwort.')
w(3,'Wir hatten überall dasselbe Passwort','Bitte nicht nachmachen.','Überall<br>dasselbe '+k('Passwort.'),'Eine Coachin nimmt in einem hellen Raum ein Kursvideo auf',
 ['Wir hatten eine Plattform für die Kurse, ein Tool für die Termine und dazu noch ein paar andere. Zusammen waren das über 100 Euro im Monat.','Das Passwort war überall dasselbe, weil wir sonst durcheinandergekommen wären. Bitte nicht nachmachen.','Heute liegt das bei uns an einem Ort. Wichtiger als das Werkzeug ist beim ersten Kurs aber, womit du anfängst. Und das ist nicht die Kamera.'],
 'Der Handgriff, ein Nachmittag','Dein erster Kurs passt auf ein Blatt Papier.',
 [('Schreib auf, was man danach kann.','Ein Thema kauft kaum jemand. Ein Ergebnis schon. Das Beispiel unten zeigt den Unterschied.'),('Frag fünf Leute, ob sie vorbestellen würden.','Fünf Zusagen sagen dir mehr als hundert Likes, und du weißt es, bevor du etwas aufgenommen hast.'),('Plane vom Ende her.','Was muss jemand können, kurz bevor er es schafft? Und davor? So kommst du auf drei bis sechs Module.'),('Halte die Lektionen kurz.','5 bis 15 Minuten, jede mit einer kleinen Aufgabe. Gib lieber Geld für ein gutes Mikrofon aus als für eine Kamera.')],
 [('Ein Thema','„Zeitmanagement für Selbstständige“'),('Ein Ergebnis','„Danach kannst du deine Woche so planen, dass jeden Tag zwei Stunden für dein eigenes Projekt übrig bleiben.“')],
 ['Mit Pro legst du den Kurs an und verkaufst ihn über deine eigene Kasse. Wer kauft, landet direkt in deinem Lernbereich.'],
 'Pro ansehen','/pricing','Nächste Woche geht es um einen Termin, für den es fünf Mails gebraucht hat. Und darum, was du im Gespräch dann fragst.')
w(4,'Passt dir Dienstag?','Donnerstag wäre super, ach nein, da ist Elternabend.','Passt dir<br>'+k('Dienstag?'),'Zwei Menschen sitzen mit Kaffee auf einem Sofa und reden',
 ['„Dienstag geht leider nicht, Mittwoch erst ab vier. Donnerstag wäre super, ach nein, da ist Elternabend.“','Nach der fünften Mail steht der Termin. Mit einem Buchungslink sparst du dir das, und für den Anfang reichen zwei feste Zeitfenster pro Woche. Dienstag von 10 bis 12 zum Beispiel und Donnerstag von 16 bis 18 Uhr.','Bleibt die Frage, was du in dem Gespräch eigentlich sagst. Dafür haben wir dir einen Ablauf aufgeschrieben.'],
 'Der Handgriff, 30 Minuten','Ein erstes Gespräch, das sich nicht nach Verkaufen anfühlt.',
 [('Die ersten 5 Minuten: ankommen.','Frag: „Was hat dich dazu gebracht, dich gerade jetzt zu melden?“ Und dann lass die Person ausreden.'),('Die nächsten 15 Minuten: verstehen.','„Was hast du schon versucht?“ und „Was wäre anders, wenn das gelöst ist?“ Mit diesen beiden Fragen kommst du weit.'),('Dann 5 Minuten: dein Vorschlag.','Sag in zwei, drei Sätzen, wie du helfen würdest, wie lange es dauert und was es kostet.'),('Die letzten 5 Minuten: festmachen.','Vereinbart, wie es weitergeht, am besten mit Datum. Wenn du nicht die richtige Person bist, sag auch das. So etwas spricht sich herum.')],
 [('Ein Satz für den Zettel neben dem Bildschirm','„Erst fragen, dann zuhören, dann vorschlagen.“')],
 ['Deine Buchungsseite in Studio Pro ist mit deinem Google Kalender verbunden. Wer einen Termin möchte, sieht, wann du frei bist, und trägt sich selbst ein.'],
 'Zu meiner Buchungsseite','/','Ab jetzt bekommst du jeden Donnerstag „Reichlich Ideen“ von uns, jedes Mal mit einem Handgriff zum Ausprobieren.')
if __name__=='__main__':
    import hashlib
    from playwright.sync_api import sync_playwright
    from PIL import Image
    ff=''.join(f"@font-face{{font-family:Georgia;font-style:{s};src:url(f/package/files/gelasio-latin-400-{s}.woff2);}}" for s in ('normal','italic')); sh=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
        for n,h in M.items():
            open(n+'.html','w').write(h); print(n,len(h),hashlib.sha256(h.encode()).hexdigest())
            open('p.html','w').write(h.replace(I,'../magazin/').replace(A,'../neu/').replace('<style>','<style>'+ff,1))
            g=b.new_page(viewport={'width':390,'height':800},device_scale_factor=1.5); g.goto('file:///home/claude/mails/mag2/p.html'); g.wait_for_timeout(400)
            print(g.evaluate('document.documentElement.scrollWidth'),end=' '); g.screenshot(path=n+'.png',full_page=True); sh.append(Image.open(n+'.png').convert('RGB'))
    c=Image.new('RGB',(sum(s.width+30 for s in sh)-30,max(s.height for s in sh)),(205,200,196)); x=0
    for s in sh: c.paste(s,(x,0)); x+=s.width+30
    c.save('/home/claude/mails/magazin/Alle fuenf Mails.png')
