#!/usr/bin/env python3
"""28-12-2026: STAR Ace 1.3.2, Poppy Pop 1.5.11, AriaNotes 1.4.0 y otras apps al dia. Correr UNA vez desde la raiz y luego _tools/seo_gen.py"""
import re, sys
L = "en es pt de fr it nl pl tr ja ko th id zh zh-hant".split()
# S: STAR (portada y seccion) | T: multijugador | P: Poppy (portada y seccion) | Q: tres puntos de Poppy
D = {
"en": ("Fly with Cosmo, the otter pilot: barrel rolls, homing missiles and ten giant bosses that break apart as you fight.", "Versus and co-op for 2 to 4 pilots",
 "Match flowers through a 50-chapter story, place flower blocks at your own pace, or play four 30-second minigames on iPhone and iPad.", ["Story, Garden Blocks and minigames", "No ads, no subscription", "Story progress synced through iCloud"]),
"es": ("Vuela con Cosmo, la nutria piloto: toneles, misiles guiados y diez jefes gigantes que se rompen por partes mientras peleas.", "Versus y cooperativo de 2 a 4 pilotos",
 "Combina flores en una historia de 50 capítulos, coloca bloques de flores a tu ritmo o juega cuatro minijuegos de 30 segundos en iPhone y iPad.", ["Historia, Bloques y minijuegos", "Sin anuncios ni suscripción", "Avance de la historia sincronizado por iCloud"]),
"pt": ("Voe com Cosmo, a lontra piloto: giros, mísseis teleguiados e dez chefes gigantes que se despedaçam durante a luta.", "Versus e cooperativo para 2 a 4 pilotos",
 "Combine flores em uma história de 50 capítulos, encaixe blocos de flores no seu ritmo ou jogue quatro minijogos de 30 segundos no iPhone e no iPad.", ["História, Garden Blocks e minijogos", "Sem anúncios e sem assinatura", "Progresso da história sincronizado pelo iCloud"]),
"de": ("Fliege mit Cosmo, dem Otterpiloten: Fassrollen, Lenkraketen und zehn riesige Bosse, die im Kampf auseinanderbrechen.", "Versus und Koop für 2 bis 4 Piloten",
 "Kombiniere Blumen in einer Geschichte mit 50 Kapiteln, lege Blumenblöcke in deinem Tempo oder spiele vier 30-Sekunden-Minispiele auf iPhone und iPad.", ["Story, Garden Blocks und Minispiele", "Keine Werbung, kein Abo", "Story-Fortschritt über iCloud synchronisiert"]),
"fr": ("Volez avec Cosmo, la loutre pilote : tonneaux, missiles guidés et dix boss géants qui se brisent pendant le combat.", "Versus et coopération de 2 à 4 pilotes",
 "Associez des fleurs dans une histoire en 50 chapitres, posez des blocs de fleurs à votre rythme ou jouez à quatre mini-jeux de 30 secondes sur iPhone et iPad.", ["Histoire, Garden Blocks et mini-jeux", "Sans publicité ni abonnement", "Progression de l’histoire synchronisée via iCloud"]),
"it": ("Vola con Cosmo, la lontra pilota: avvitamenti, missili guidati e dieci boss giganti che vanno in pezzi durante lo scontro.", "Versus e cooperativa da 2 a 4 piloti",
 "Abbina i fiori in una storia di 50 capitoli, sistema blocchi di fiori con calma o gioca a quattro minigiochi da 30 secondi su iPhone e iPad.", ["Storia, Garden Blocks e minigiochi", "Niente pubblicità, niente abbonamento", "Progressi della storia sincronizzati con iCloud"]),
"nl": ("Vlieg met Cosmo, de otterpiloot: rollen, geleide raketten en tien reusachtige eindbazen die tijdens het gevecht uit elkaar vallen.", "Versus en co-op voor 2 tot 4 piloten",
 "Combineer bloemen in een verhaal van 50 hoofdstukken, leg bloemblokken in je eigen tempo of speel vier minigames van 30 seconden op iPhone en iPad.", ["Verhaal, Garden Blocks en minigames", "Geen advertenties, geen abonnement", "Verhaalvoortgang gesynchroniseerd via iCloud"]),
"pl": ("Leć z Cosmo, wydrą-pilotem: beczki, naprowadzane rakiety i dziesięciu ogromnych bossów, którzy rozpadają się w trakcie walki.", "Versus i kooperacja dla 2–4 pilotów",
 "Łącz kwiaty w historii z 50 rozdziałami, układaj kwiatowe bloki we własnym tempie albo zagraj w cztery 30-sekundowe minigry na iPhonie i iPadzie.", ["Historia, Garden Blocks i minigry", "Bez reklam i bez subskrypcji", "Postęp historii synchronizowany przez iCloud"]),
"tr": ("Su samuru pilot Cosmo ile uç: takla manevraları, güdümlü füzeler ve savaş sırasında parçalanan on dev patron.", "2–4 pilot için Versus ve iş birliği",
 "50 bölümlük bir hikâyede çiçekleri eşleştir, çiçek bloklarını kendi hızında yerleştir ya da iPhone ve iPad’de 30 saniyelik dört mini oyun oyna.", ["Hikâye, Garden Blocks ve mini oyunlar", "Reklam yok, abonelik yok", "Hikâye ilerlemesi iCloud ile eşitlenir"]),
"ja": ("カワウソのパイロット、コスモと出撃。バレルロールと誘導ミサイルで、戦うほどに壊れていく10体の巨大ボスに挑もう。", "2〜4人の対戦と協力プレイ",
 "全50章のストーリーで花をそろえ、花のブロックを自分のペースで並べ、iPhoneとiPadでは30秒のミニゲーム4種も楽しめます。", ["ストーリー、Garden Blocks、ミニゲーム", "広告なし、サブスクなし", "ストーリーの進行状況をiCloudで同期"]),
"ko": ("수달 파일럿 코스모와 함께 비행하세요. 배럴 롤과 유도 미사일로, 싸울수록 부서지는 거대 보스 10종에 맞서세요.", "2~4인 대전 및 협동 플레이",
 "50장 스토리에서 꽃을 맞추고, 꽃 블록을 천천히 놓고, iPhone과 iPad에서는 30초 미니게임 4종도 즐겨 보세요.", ["스토리, Garden Blocks, 미니게임", "광고 없음, 구독 없음", "iCloud로 스토리 진행 상황 동기화"]),
"th": ("บินไปกับ Cosmo นักบินตัวนาก: ม้วนตัวหลบ ยิงมิสไซล์นำวิถี และสู้กับบอสยักษ์สิบตัวที่แตกเป็นชิ้นระหว่างการต่อสู้", "โหมดต่อสู้และร่วมมือสำหรับ 2–4 นักบิน",
 "จับคู่ดอกไม้ในเนื้อเรื่อง 50 บท วางบล็อกดอกไม้ตามจังหวะของคุณ หรือเล่นมินิเกม 30 วินาทีสี่เกมบน iPhone และ iPad", ["เนื้อเรื่อง, Garden Blocks และมินิเกม", "ไม่มีโฆษณา ไม่ต้องสมัครสมาชิก", "ซิงค์ความคืบหน้าเนื้อเรื่องผ่าน iCloud"]),
"id": ("Terbang bersama Cosmo, pilot berang-berang: manuver putar, misil pelacak, dan sepuluh bos raksasa yang hancur sebagian demi sebagian saat bertarung.", "Versus dan kooperatif untuk 2 hingga 4 pilot",
 "Cocokkan bunga dalam cerita 50 bab, susun blok bunga sesuai ritmemu, atau mainkan empat minigame 30 detik di iPhone dan iPad.", ["Cerita, Garden Blocks, dan minigame", "Tanpa iklan, tanpa langganan", "Kemajuan cerita disinkronkan lewat iCloud"]),
"zh": ("与水獭飞行员 Cosmo 一起出击：横滚闪避、发射追踪导弹，迎战十个会在战斗中逐块碎裂的巨型 Boss。", "支持 2 至 4 名飞行员对战与合作",
 "在 50 章的故事中消除花朵，按自己的节奏摆放花朵方块，或在 iPhone 和 iPad 上玩四款 30 秒小游戏。", ["故事、Garden Blocks 与小游戏", "无广告，无订阅", "故事进度通过 iCloud 同步"]),
"zh-hant": ("與水獺飛行員 Cosmo 一起出擊：橫滾閃避、發射追蹤飛彈，迎戰十個會在戰鬥中逐塊碎裂的巨型 Boss。", "支援 2 至 4 名飛行員對戰與合作",
 "在 50 章的故事中消除花朵，按自己的節奏擺放花朵方塊，或在 iPhone 和 iPad 上玩四款 30 秒小遊戲。", ["故事、Garden Blocks 與小遊戲", "無廣告，無訂閱", "故事進度透過 iCloud 同步"]),
}
def uno(pat, rep, s, donde):
    s, n = re.subn(pat, lambda m: rep(m), s, count=1, flags=re.S)
    if n != 1: sys.exit("NO ENCONTRADO: " + donde)
    return s
sal = {}
for l in L:
    fn = "index.html" if l == "en" else l + "/index.html"; t = open(fn, encoding="utf-8").read(); S, T, P, Q = D[l]
    t = uno(r"(<h2>STAR Ace[^<]*</h2><p>)(.*?)(</p>)", lambda m: m[1] + S + m[3], t, l + " portada star")
    t = uno(r"(<h2>Poppy Pop[^<]*</h2><p>)(.*?)(</p>)", lambda m: m[1] + P + m[3], t, l + " portada poppy")
    i = t.index('id="staracce"'); j = t.index('id="poppypop"'); k = t.index("</section>", j); a, b = t[i:j], t[j:k]
    a = uno(r"(</h3>\s*<p>)(.*?)(</p>)", lambda m: m[1] + S + m[3], a, l + " star p")
    a = uno(r'<div><b data-n="5">5?</b><span>[^<]*</span></div>\s*<div><b data-n="5">5?</b>', lambda m: '<div><b data-n="10">10</b>', a, l + " star cifras")
    a = uno(r"(<li>)(.*?)(</li>)", lambda m: m[1] + T + m[3], a, l + " star li")
    b = uno(r"(</h3>\s*<p>)(.*?)(</p>)", lambda m: m[1] + P + m[3], b, l + " poppy p")
    b = uno(r'(<ul class="ticks">)(.*?)(</ul>)', lambda m: m[1] + "".join("<li>%s</li>" % q for q in Q) + m[3], b, l + " poppy li")
    sal[fn] = t[:i] + a + b + t[k:]
def cambia(fn, pares):
    t = open(fn, encoding="utf-8").read()
    for a, b in pares:
        if a not in t: sys.exit("NO ENCONTRADO en %s: %s" % (fn, a[:70]))
        t = t.replace(a, b)
    sal[fn] = t
cambia("_tools/geo_content.py", [
 ("Updated December 23, 2026", "Updated December 28, 2026"), ("Actualizado el 23 de diciembre", "Actualizado el 28 de diciembre"),
 ("'staracce':['Apple Watch','iPhone']", "'staracce':['Apple Watch','iPhone','iPad']"), ("'staracce':'watchOS, iOS'", "'staracce':'watchOS, iOS, iPadOS'"),
 ("'title':'STAR Ace: Space Shooter — for Apple Watch and iPhone | ARIAgames'", "'title':'STAR Ace: Space Shooter — for Apple Watch, iPhone and iPad | ARIAgames'"),
 ("STAR Ace is an arcade space shooter for Apple Watch and iPhone with a full story, huge bosses", "STAR Ace is an arcade space shooter for Apple Watch, iPhone and iPad with a full story, ten huge bosses"),
 ("is an arcade rail shooter for Apple Watch and iPhone. You fly", "is an arcade rail shooter for Apple Watch, iPhone and iPad. You fly"),
 ("Its worlds include stormy seas", "The first two sectors fly over open sea at sunset. Other worlds include stormy seas"),
 ("Fight huge bosses that lose parts", "Fight ten huge bosses that lose parts"),
 ("'title':'STAR Ace: Space Shooter — para Apple Watch y iPhone | ARIAgames'", "'title':'STAR Ace: Space Shooter — para Apple Watch, iPhone y iPad | ARIAgames'"),
 ("STAR Ace es un juego de naves para Apple Watch y iPhone con historia completa, jefes enormes", "STAR Ace es un juego de naves para Apple Watch, iPhone y iPad con historia completa, diez jefes enormes"),
 ("es un juego de naves arcade para Apple Watch y iPhone. Vuelas", "es un juego de naves arcade para Apple Watch, iPhone y iPad. Vuelas"),
 ("Sus mundos incluyen mares tormentosos", "Los dos primeros sectores vuelan sobre mar abierto al atardecer. Otros mundos incluyen mares tormentosos"),
 ("Enfrenta jefes enormes que", "Enfrenta diez jefes enormes que"),
 ("'title':'Poppy Pop — Flower match-3 puzzle for Apple Watch, iPhone and iPad | ARIAgames'", "'title':'Poppy Pop — Flower block puzzle and match-3 for Apple Watch, iPhone and iPad | ARIAgames'"),
 ("Poppy Pop is a cozy flower match-3 puzzle game for Apple Watch, iPhone and iPad with 50 chapters and hand-painted art.", "Poppy Pop is a cozy flower puzzle game for Apple Watch, iPhone and iPad: a 50-chapter match-3 story, flower blocks and 30-second minigames."),
 ("'Keep playing in Endless mode after you finish the story.'", "'Garden Blocks: drag flower blocks onto the bed, fill rows or columns and watch them bloom. No timer, no lives.','Minigames on iPhone and iPad: Egg Rush, Garden Slash, Brave Bee and Quick Bloom, 30 seconds each against three rivals.','Versus: live duels for 2 to 4 players with Game Center or on the same Wi-Fi.'"),
])
cambia("llms.txt", [
 ("STAR Ace also runs on iPhone, and Poppy Pop also runs on iPhone and iPad", "STAR Ace and Poppy Pop also run on iPhone and iPad"),
 ("arcade rail shooter for Apple Watch and iPhone. Full story, bosses", "arcade rail shooter for Apple Watch, iPhone and iPad. Full story, ten bosses"),
 ("flower match-3 puzzle for Apple Watch, iPhone and iPad. 50 chapters in 10 worlds and an endless mode.", "flower puzzle for Apple Watch, iPhone and iPad. 50-chapter match-3 story in 10 worlds, Garden Blocks (flower block puzzle) and four 30-second minigames on iPhone and iPad."),
 ("- [ARIAemu 3D]", "- [AriaNotes](https://apps.apple.com/app/id6835120632): meeting transcription and minutes on device for iPhone, iPad and Apple Watch. Requires Apple Intelligence. Free with In-App Purchase.\n- [ARIA WorkCare](https://apps.apple.com/app/id6815043712): rest and wellbeing companion for work, iPhone and Apple Watch. Free. Not a medical device.\n- [Cachai Alerta](https://apps.apple.com/app/id6829466598): map and alerts for earthquakes, wildfires and storms in Chile. Free. Not an official emergency service.\n- [ARIAemu 3D]"),
])
cambia("go/index.html", [("Kart Watch GP: Series 10 o posterior", "Kart Watch GP: Series 8 o posterior"), ("Kart Watch GP: Series 10 or later", "Kart Watch GP: Series 8 or later"),
 ("Shooter espacial para Apple Watch", "Shooter espacial · Apple Watch, iPhone y iPad"), ("Space shooter for Apple Watch", "Space shooter · Apple Watch, iPhone &amp; iPad"),
 ("STAR Ace: Series 8 o posterior.", "STAR Ace: Series 8 o posterior, iPhone y iPad."), ("STAR Ace: Series 8 or later.", "STAR Ace: Series 8 or later, iPhone and iPad.")])
q = lambda i, img, n, s: '<a class="ap-q" href="https://apps.apple.com/app/id%s" target="_blank" rel="noopener"><img src="/img/%s" alt=""><div><b>%s</b><small>%s</small></div><span class="act">Get · Free</span></a> ' % (i, img, n, s)
cambia("apps/index.html", [('Get · $4.99', 'Get · Free'), ('Available · $4.99', 'Available · Free · In-App Purchases'), ('New 1.3<', 'New 1.4<'),
 ("<li>Attach documents</li>", "<li>Attach documents</li><li>All commitments in one list</li>")])
t = sal["apps/index.html"]
m = '<a class="ap-q" href="/sportsrings/SportsRings-Rokid.apk"'
if t.count(m) != 1: sys.exit("apps: ancla")
sal["apps/index.html"] = t.replace(m, q("6815043712", "workcare_app.jpg", "ARIA WorkCare", "iPhone · Apple Watch") + q("6829466598", "cachai_app.jpg", "Cachai Alerta", "Chile · iPhone · Apple Watch") + m)
if "--ver" in sys.argv: print("todo calza:", len(sal), "archivos"); sys.exit()
for fn, t in sal.items(): open(fn, "w", encoding="utf-8").write(t)
print("escritos", len(sal))
