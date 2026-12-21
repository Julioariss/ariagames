# ESTÁNDAR MÍNIMO (Julio, 5-dic-2026): "Este es el standard, nunca algo peor" = reel STAR Ace Navidad v2
- Plantilla: ~/Developer/NovaStrike/build_out/reel_sale2/mk.sh + wrist.py (muñeca real con pantalla verde -> gameplay real del reloj con seguimiento por cuadro, a velocidad real y en ACCIÓN; anime vertical a pantalla completa; iPhone vertical a pantalla completa con cabecera limpia; todo 9:16 sin franjas; música nueva de Gemini; cierre con oferta + Download on the App Store).
- PROHIBIDO: clips horizontales con franjas en un reel, gameplay lento o de intro sin acción, menos de 30 fps reales (fps_check), material reciclado sin revisar.

# REGLA N°1 (Julio, 4-dic-2026): TODO video de juego debe verse FLUIDO y RÁPIDO
- Antes de publicar: python3 _tools/fps_check.py <video> 30 (STAR Ace: 40). Si dice FALLA: NO publicar.
- STAR Ace: grabar SOLO con ~/Developer/NovaStrike/build_out/video1/rec.sh (paso fijo SF_DBG_FIXDT, un simulador a la vez, 60 fps). La grabación vieja salía a 2,5 fps y Julio borró esos reels.

> LEER SIEMPRE LAS SECCIONES 11-18 (formula viral, EE.UU., TikTok, ARIA).
# PLAYBOOK MAESTRO ARIAgames v2 (13-nov-2026)
Reemplaza al v1 (archivado en PLAYBOOK_v1_archivado.md; NO leerlo ni seguir PROMPT_*.md antiguos). Si algo aquí contradice otro archivo, manda este, salvo las cifras de las apps: esas salen de content/APPS_STATUS.md.

## 0. OBJETIVO
Descargas y compras de Poppy Pop, STAR Ace y Kart Watch GP, y descargas y SEGUIDORES con los emuladores gratis ARIAemu y ARIAemu 3D (sección 10), con gasto US$0.
Diagnóstico al 13-nov: ~8 descargas/día en total; IG 63 seguidores (533 seguidos), TikTok ~32; casi todas las ventas históricas son de CHILE.
Metas a 30 días: IG 300 seguidores, TikTok 300, 1 reel con >2.000 vistas por semana, 15 descargas/día.
Número que manda cada semana: vistas de NO seguidores por reel y visitas al perfil. Lo que suba eso se repite; lo que no, se cambia.

## 1. REGLAS DURAS (nunca se rompen)
1. US$0. Nunca pedir ni escribir credenciales ni resolver captchas: si una red pide login, anotarlo, avisar a Julio y seguir con la otra.
2. No borrar publicaciones ni cuentas. No enviar códigos, regalos ni DMs en frío sin OK de Julio.
3. Nunca nombrar juegos, personajes ni marcas de terceros en videos, captions, comentarios o prompts de Gemini.
4. Solo personajes y diseños OFICIALES (FICHAS_PERSONAJES.md, arte en ~/Developer/<juego> y art/). Nunca inventar personajes, logos ni cifras.
5. Sin spam: comentarios distintos y específicos al post, en el idioma de la cuenta, sin links en posts ajenos.
6. Chrome solo en la sesión "Julio Aris Serey". Una pestaña a la vez.
7. Nunca publicar un video que no pase el CONTROL DE CALIDAD (sección 4.6). Es preferible no publicar ese día y avisar.

## 2. JORNADA DIARIA (una corrida, ~60-90 min)
Orden fijo. Si un paso falla, aplicar la sección 8 y seguir con el siguiente; nunca abandonar la jornada entera por un paso.
1. PREPARAR (5 min): `git pull` (si falla, seguir igual). Leer este archivo, APPS_STATUS.md, las últimas 6 líneas de cm_log.md y content/targets.md.
2. PENDIENTES DE AYER (5 min): comentario de desarrollador con link en el video de TikTok de ayer si ya salió de revisión (tiktokstudio/comment/<id>, máx. 150 caracteres); responder comentarios y DMs de quien nos escribió.
3. CONTENIDO (40-50 min): producir y publicar el reel del día (sección 4).
4. INTERACCIÓN (15-20 min): sección 5.
5. MÉTRICAS (5 min): agregar 1 fila a content/metrics.csv (sección 6).
6. CIERRE: 1 línea en cm_log.md con el formato de la sección 9; commit + push (si el push falla, dejar el commit local); resumen a Julio (máx. 5 líneas) y enviarle el archivo del video publicado.
Corrida de reintento (12:00): si cm_log ya tiene "MARKETING DIARIO OK" de hoy, hacer solo SEGUNDA RONDA (máx. 15 min): comentario dev en TikTok si ya es público, responder comentarios/DMs, y 3 comentarios más en cuentas de targets.md. Si no lo tiene, jornada completa.

## 3. HECHOS DE LAS APPS
Fuente: content/APPS_STATUS.md (actualizado 13-nov). Antes de escribir una cifra en pantalla o en un caption, comprobar que está ahí. Las tres son gratis con compra única dentro de la app. Link único: ariagames.dev/go.

## 4. CONTENIDO: 1 reel al día (IG + TikTok, el mismo archivo)
### 4.1 Calendario
Rotación Poppy Pop → STAR Ace → ARIAemu → Kart Watch GP → ARIAemu 3D (ver en cm_log cuál fue ayer). Nunca la misma app dos días seguidos. Si ARIAemu 3D aún no está a la venta (APPS_STATUS.md), su turno pasa a ARIAemu. Para los emuladores rige la sección 10 (reemplaza a 4.2-4.6 donde contradiga).
Idioma del texto en pantalla y del caption: INGLÉS TODOS LOS DÍAS (desde 29-nov el público principal es EE.UU.: ahí está la mayoría de las descargas en App Store Connect). Sin ubicación de Chile. Ver sección 13.
Cada reel muestra una ESCENA o capítulo distinto del juego (otro mundo, otro jefe, otro piloto, otro modo). Revisar clips_used.md y no repetir escena ni gancho de los últimos 10 reels. Kart: rotar piloto (siguiente: Hazel).

### 4.2 Estructura obligatoria (15-30 s, 1080x1920, 30 fps)
1. 0-2 s GANCHO: clip de Gemini con el personaje oficial + texto grande (una pregunta o un reto). Sin logo ni intro lenta al principio.
2. 2-20 s CUERPO: alternar clips de Gemini (mínimo 2 clips NUEVOS generados hoy; STAR Ace y Kart igual) con gameplay REAL en video (máx. 3 segmentos de 2-4 s; nunca capturas fijas). Un texto corto por segmento.
3. Últimos 3-4 s CIERRE: beneficio + "FREE ON IPHONE + APPLE WATCH" (Kart: "FREE ON APPLE WATCH") + "ARIAGAMES.DEV/GO".
Textos dentro de la zona segura (y entre 245 y 1250 de 1920), tipografía gruesa con borde; máx. 5 palabras por línea.

### 4.3 Estilo por juego (fiel a los personajes oficiales)
- STAR Ace: acción anime de los 90. Tarjetas "WARNING" con franjas rojas y amarillas, texto metálico, cortes rápidos con destello blanco, temblor en los jefes. Plantilla aprobada: _tools/build_star_x_20261111.py (referencia: content/2026-11-11/daily_20261111_staracce_v2_en.mp4).
- Poppy Pop: aventura mágica anime kawaii, no demasiado rosa; Lila oficial (mismo traje, pelo y estatura siempre), jefes oficiales. Transiciones suaves, orden de la historia.
- Kart Watch GP: 3D de calidad de película animada; el piloto del día y su vehículo oficiales; los vehículos SIEMPRE avanzan hacia adelante (frase literal de APPS_STATUS.md en el prompt). Transiciones suaves.
Si no existe plantilla para Poppy o Kart, copiar la estructura de build_star_x_20261111.py cambiando paleta, tipografía y transiciones al estilo del juego, y guardar la nueva plantilla en _tools/.

### 4.4 Clips de Gemini (gemini.google.com, sesión de Julio)
"Crear vídeo" → subir 1 imagen oficial como referencia → elegir Vertical (9:16) → prompt en inglés que empiece con "Animate this exact character/scene…", describa la acción y termine con "keep the exact design and colors, no text, no extra characters".
Descargar y revisar 3 fotogramas de cada clip: si el personaje cambió (colores, ropa, especie) o aparece texto o un personaje ajeno, descartar y regenerar.
Cuota: unos 3 clips por día. Si se agota: usar clips generados antes que NUNCA se hayan publicado (anotados en clips_used.md); si no hay, no publicar hoy, avisar a Julio y dejar el reel montado para mañana.

### 4.5 Música
Siempre generada en Gemini ("Crear música"), instrumental, una pista NUEVA por video, descargada como "Solo audio MP3". Nunca usar solo la música del juego ni repetir pista.
- STAR Ace: rock rápido ~170 BPM, guitarras distorsionadas, doble bombo, melodía de sintetizador cuadrado, heroico.
- Poppy Pop: orquestal de aventura mágica, alegre, con campanas y cuerdas, ~130 BPM.
- Kart Watch GP: funk-rock de carreras, bajo marcado y metales, ~150 BPM.
Golpe fuerte en el primer segundo y final con remate (cortar la pista para que el remate caiga en el cierre).

### 4.6 CONTROL DE CALIDAD (obligatorio antes de publicar)
Generar una hoja de contactos (1 fotograma cada 2 s) y mirarla. Publicar solo si TODAS son verdad:
[ ] 1080x1920, 15-30 s, con audio, sin franjas negras ni video horizontal incrustado.
[ ] Gancho con texto visible en el primer segundo.
[ ] Al menos 2 clips de Gemini nuevos y gameplay real en video.
[ ] QA DE MOVIMIENTO superado (ver REGLA DE DIRECCIÓN DE MOVIMIENTO al final: el vehículo avanza hacia adelante, piloto mirando al frente, llamas/polvo atrás).
[ ] Personajes idénticos a los oficiales; ningún personaje, logo o marca ajenos.
[ ] Ningún texto de interfaz o diálogo del juego tapado o cortado por nuestros textos; nada fuera de la zona segura.
[ ] Cifras y plataformas iguales a APPS_STATUS.md.
[ ] Música nueva de Gemini del estilo del juego.
[ ] Cierre con ariagames.dev/go.
Si falla una, corregir y repetir el control. Tras 2 intentos fallidos: no publicar, enviar el video a Julio con el motivo.
Formato nuevo (plantilla que Julio no ha visto): enviar a Julio y esperar su OK antes de publicar.

### 4.7 Publicación
- Archivo < 10 MB para subir desde la sesión: comprimir a ~2 Mbps, copiar a ~/Downloads y prepararlo con device_stage_files.
- Instagram: Crear → Publicación → subir → en "Recortar" elegir 9:16 → portada con el personaje (no negra ni blanca) → caption → etiqueta de IA ON → Facebook OFF → Compartir. Después, comentario propio: "Dev here 👋 <juego> is free to try: https://apps.apple.com/app/id<ID>".
- TikTok API (Composio, desde 21-dic-2026): cuenta alias "ariagames-app" (id tiktok_jar-ainoi, ARIAgames). NUNCA usar la cuenta "ariagames" (tiktok_butane-awave) = TikTok personal de Julio. Métricas diarias por TIKTOK_LIST_VIDEOS y TIKTOK_GET_USER_STATS (gratis, sin Chrome ni captcha). Publicar: probar TIKTOK_UPLOAD_VIDEO + TIKTOK_PUBLISH_VIDEO con privacy PUBLIC_TO_EVERYONE y etiqueta de IA si el esquema la admite; si falla (p. ej. unaudited_client / solo privado / inbox) o no hay campo de IA, publicar por TikTok Studio como abajo. Si TikTok Studio pide captcha: no tocarlo, publicar por API o dejarlo anotado.
- TikTok Studio: subir → descripción → Mostrar más → "Contenido generado por IA" ON → Publicar. El comentario dev va al día siguiente (queda en revisión).
- Caption: 1 frase con el gancho + 1 frase con qué es el juego (palabras que la gente busca: "space shooter", "match-3 puzzle", "kart racing", "Apple Watch game", "iPhone game") + "link in bio: ariagames.dev/go" + 3-5 hashtags específicos. Sin bloques de 30 hashtags.
- Verificar que el reel aparece en el perfil. Anotar la escena y los clips usados en clips_used.md.

## 5. INTERACCIÓN (lo que más ha fallado: 1-3 comentarios al día)
Las búsquedas por hashtag devuelven posts viejos. NO usarlas como fuente principal. Fuente principal: content/targets.md (lista de cuentas).
Cada día, por red (IG y TikTok):
1. Abrir el perfil de 8-10 cuentas de targets.md (rotar: empezar por las que llevan más días sin visita) y comentar su post más reciente SI tiene menos de 72 h. Meta: 6 comentarios por red. Mínimo aceptable: 4.
2. Comentario: 1-2 frases sobre ALGO CONCRETO del post, en su idioma. Mencionar que somos desarrolladores o nuestro juego solo si viene al caso y como máximo 1 de cada 3 comentarios. Sin links.
3. Responder a quien respondió a nuestros comentarios anteriores (eso es lo que trae visitas al perfil).
4. Mantener la lista: si una cuenta lleva 14 días sin publicar, marcarla "inactiva"; agregar 2 cuentas nuevas por día sacadas de "Sugerencias para ti" de las cuentas que mejor funcionan, de quienes comentan en ellas y de la pestaña Reels/Para ti. Criterio: 1.000-200.000 seguidores, publica al menos 2 veces por semana, tema Apple Watch / juegos de iPhone / indie dev / gaming chileno.
Seguir cuentas: IG sigue a 533 y lo siguen 63, mala proporción. NO seguir a nadie nuevo salvo creadores que nos respondieron (máx. 3 por día). No dejar de seguir en masa.

## 6. MÉTRICAS Y REVISIÓN SEMANAL
Cada día, una fila en content/metrics.csv: fecha, seguidores_ig, seguidores_tiktok, juego, idioma, gancho, vistas_ig_24h_del_reel_de_ayer, vistas_tiktok_24h, likes, comentarios, comentarios_hechos_ig, comentarios_hechos_tiktok.
Lunes (dentro de la misma jornada): leer la semana en metrics.csv y escribir 5 líneas en claude/growth_log.md (Projects): mejor y peor reel y por qué (gancho, juego, idioma), qué cuentas de targets.md nos respondieron, y 2 cambios concretos para la semana. Aplicarlos: repetir el tipo de gancho ganador con otra escena; abandonar el perdedor.

## 7. COMUNIDAD Y CREADORES
Responder todos los comentarios en nuestros posts y los DMs de quien nos escribió (plantillas en content/dm_templates.md), el mismo día. Si un creador muestra interés o pide un código, avisar a Julio y esperar. Los DMs personales de la cuenta (familia y amigos de Julio) no se tocan.
Oportunidad abierta: FestiGame (Chile, 10-13 dic). Comentar sus posts en español; el DM pidiendo espacio lo aprueba Julio.

## 8. SI ALGO FALLA
- Sin Mac o sin Chrome: no marcar la jornada; avisar a Julio en 1 línea.
- Una red pide login: saltarla, hacer la otra, avisar.
- Gemini sin cuota o no carga: sección 4.4 (clips no publicados; si no hay, no publicar).
- La subida falla 2 veces: guardar el archivo en ~/Downloads, avisar a Julio con la ruta; seguir con interacción y métricas.
- Un botón no responde tras 2-3 intentos: no insistir en bucle; anotar y pasar al siguiente paso.
- Jornada incompleta: registrar "MARKETING DIARIO PARCIAL" con lo que faltó (el reintento de las 12:00 la completa).

## 9. REGISTRO
cm_log.md, una línea: `AAAA-MM-DD MARKETING DIARIO OK|PARCIAL: reel <juego> "<gancho>" (<idioma>, <n> clips Gemini, música "<pista>", archivo) IG <id> / TikTok <estado>; QA ok; comentarios IG <n> TikTok <n>; respuestas <n>; seguidores IG <n> TikTok <n>; pendientes: <...>`

## REGLA DE DIRECCIÓN DE MOVIMIENTO (vehículos, aviones, naves) — orden de Julio 14-nov, OBLIGATORIA
Problema: la IA confunde si el vehículo avanza hacia adelante o hacia atrás y el video se ve extraño. Se previene en el PROMPT y se verifica en el QA.
PROMPT (incluir TODO, en inglés, en cada clip con algo que se mueve):
"The [kart/plane/ship] moves FORWARD only: its nose/front points exactly in the direction of travel and the driver/pilot looks straight ahead in that direction, never looking back. Wheels/propellers/engines spin forward. Exhaust flames, dust, sparks and contrails trail BEHIND it, on the opposite side of the direction of travel. The track/ground/clouds/background stream past in the opposite direction. Camera: [chase camera directly behind, OR front camera as it approaches, OR steady side tracking shot where the nose leads the frame]. Never reversing, never drifting sideways without advancing, no spinning, no backwards motion."
EVITAR en el prompt: "drift", "spin", "turn around", "camera orbit", "she looks at the camera/back" (el personaje no mira a cámara mientras conduce si la cámara está delante: debe mirar hacia adelante), planos laterales ambiguos.
Encuadre preferido: cámara DETRÁS (chase) con el vehículo alejándose, o delantera con el vehículo acercándose y el piloto mirando al frente; escribir 1 solo encuadre por clip.
QA DE MOVIMIENTO (además del 4.6): ver 4 fotogramas consecutivos (cada 0.3 s) y comprobar: (1) el morro apunta a la dirección de avance, (2) el piloto mira al frente, (3) llamas, polvo y chispas quedan ATRÁS, (4) el fondo corre en sentido contrario. Si UNA falla: descartar y regenerar (máx. 3 intentos); si aún falla, no usar ese clip.
Nota: la regla aplica a autos, karts, aviones, naves y cualquier cosa con dirección.

## REGLA DE MATERIAL NUEVO (orden de Julio 14-nov, OBLIGATORIA)
Cada video se hace con material NUEVO: clips Gemini recién generados (escena/personaje/ángulo distintos a clips_used.md), música nueva, y gameplay grabado nuevo (otra pantalla/nivel/momento; nunca recortar de reels anteriores). Prohibido reciclar clips, gameplay o música de videos publicados. Si la cuota de Gemini se agota, esperar o publicar menos; no reutilizar. Registrar en clips_used.md.

## REGLA DE COMENTARIOS HONESTOS
Nunca afirmar experiencias personales falsas ("justo buscaba esto", "me sirvio un monton"). Comentar solo con aprecio genuino y verificable sobre el contenido. Tras comentar, verificar que lo publicado coincide con lo que se pretendia (y no dar por no-publicado sin comprobarlo).

## NOTAS TECNICAS GEMINI/REDES (15-nov)
- Gemini musica: cambiar modelo a "Respuestas rapidas / Flash-Lite" (con Hydrogen solo da texto); Voces=Instrumental; luego volver a Hydrogen para video.
- Gemini video: si dice "trafico alto"/error, reintentar con "Rehacer>Reintentar" (a veces tarda 3-4 intentos). Subir referencia con file_upload al file-input oculto tras abrir "+".
- IG portada: el selector de fotogramas no responde; usar "Seleccionar de la computadora" (find 'hidden input type=file') con un JPG extraido del reel. TikTok: elegir fotograma en la tira y guardar por JS (boton "Guardar").
- Gameplay: los c_*.mov y d_*.mov del dir dist/epic de PetalPop son menus Watch; usar n_s12/n_story/n_boss/n_map/n_dlg (iPhone, espanol).

## ESTRATEGIA CONCHETUFIGHT (analizada 15-nov) -> sumar a la nuestra
Que hizo Ricardo Valencia (@valencia.s7, 33K IG, 1572 posts, sigue a 4750; web conchetufight.cl, gratis, sin ads): 310K visitas en 17 dias.
1. Cuenta personal con cara + nicho IA/educacion DURANTE AÑOS (1572 posts) -> audiencia previa; el juego salio a una base ya caliente.
2. Cero friccion: juego en el navegador, sin instalar, gratis. Humor chileno local (identidad = viralidad).
3. Creadores externos (YouTubers/TikTokers) hacen videos del juego solos; el sitio los muestra como "Tazos de la comunidad" (reconocimiento publico semanal = incentivo a seguir creando).
4. Medios/eventos: matinal Canal 9, speaker en Festigame (10-13 dic, Cenco Florida), charlas.
5. Historia "hecho con IA por un profe de Puerto Aysen": narrativa humana + prueba social (cifras publicas).
6. Sigue mucho (4750) = reciprocidad/comunidad; ecosistema de cuentas satelite (@eltioia.cl).
### Adaptacion ARIAgames (costo $0)
- A) Hub de comunidad: seccion "Tazos de la comunidad" en ariagames.dev/go (quien juega/comparte Poppy Pop/STAR Ace/Kart; actualizacion semanal; pedir permiso a cada uno).
- B) Cara + historia: reels "dev log" (un papa chileno hace juegos para Apple Watch con IA); hablar en chileno en ES.
- C) Demo sin friccion: version web jugable (Poppy Pop 1 nivel en navegador) en ariagames.dev como gancho -> App Store. Evaluar.
- D) Creadores: 5 mini-creadores Watch/indie Chile por semana; codigos promo ASC (100/version) + mencion en el hub.
- E) Festigame 10-13 dic (Cenco Florida): contactar a la organizacion (@festigame) para stand/mencion; Maisheet (maisheet.com) = comunidad gamers gratis a la que unirse.
- F) Desafios compartibles: "supera mi score" + stickers de reto en stories; pedir clip del jugador y repostear.
- G) Constancia: 1 post/dia sostenido; seguir/comentar a cuentas chicas relevantes (sin spam).

## 10. EMULADORES: ARIAemu y ARIAemu 3D (orden de Julio, 22-nov-2026)
Objetivo: posicionarlos como los emuladores con los controles táctiles MÁS REALISTAS de su categoría y captar SEGUIDORES hacia la web (ariagames.dev/go). Datos solo de APPS_STATUS.md.
REGLAS EXTRA (no se rompen):
- Nunca nombrar consolas, fabricantes, juegos ni otros emuladores (ni en pantalla, caption, hashtags, comentarios ni prompts). Decir "retro handheld games", "16-bit classics", "3D classics".
- Nunca mostrar juegos comerciales, personajes ajenos ni logos de consola: solo las ROMs de prueba propias (ARIAemu: ~/Developer/ARIAemu/dist/shots y ariatest.gb; ARIAemu 3D: escenas originales con -fakeframe, ver ~/Developer/ARIAemuX/store) y la interfaz de la app.
- No se promocionan en LinkedIn. Etiqueta de precio: "100% free · no ads · no in-app purchases" (aquí SÍ es verdad; no aplica a los juegos).
REEL (15-25 s, 1080x1920; mismo control de calidad 4.6 salvo el punto de personajes):
1. 0-2 s GANCHO: primer plano de un pulgar presionando un botón que se HUNDE (o el stick 3D inclinándose) + texto "Feel every press." / "A real stick. On glass." (rotar ganchos; no repetir los de los últimos 10 reels).
2. CUERPO: grabación REAL de la app (simulador: `xcrun simctl io <id> recordVideo`, o capturas de pantalla en video que Julio grabe en el iPhone) mostrando la animación de pulsación de botones, cruceta/stick en movimiento, cambio de skins/colores, y (ARIAemu) la misma partida en iPhone y Apple Watch. Puede llevar 1-2 clips de Gemini de MANOS genéricas sujetando un teléfono con controles táctiles brillantes y translúcidos (sin marcas, sin consola reconocible, sin personajes) para reforzar el realismo. Indicar la vibración con un pulso visual sutil en cada toque.
3. CIERRE: end card de App Store ("Download on the App Store") + "100% FREE" + ariagames.dev/go.
Música: Gemini, chiptune/synthwave retro (ARIAemu) o electrónica 90s con bajo marcado (ARIAemu 3D), pista nueva cada vez.
CAPTION IG (EN) orientado a seguidores: línea 1 = gancho + qué es; "👉 Follow @ariagames.app for daily retro gaming drops"; "🔗 Free download: link in bio → ariagames.dev/go"; hashtags de descubrimiento (aprobados por Julio):
- ARIAemu: #retrogaming #retrogamer #emulator #iphonegaming #applewatch #mobilegaming #gamingsetup #handheldgaming #retrogames #8bit #16bit #pixelart #gamerlife #indiedev #freegames #iosgames #gamingcommunity #nostalgia #ariagames #ariagamesapp
- ARIAemu 3D: #retrogaming #3dgaming #emulator #iphonegaming #ipadgaming #mobilegaming #handheldgaming #retrogamer #gamingsetup #opensource #freegames #iosgames #gamerlife #indiedev #nostalgia #90sgaming #gamingcommunity #ariagames #ariagamesapp
TikTok: mismo texto con 4-5 hashtags (#retrogaming #emulator #iphonegaming #handheldgaming #ariagames). Comentario dev con link de App Store + pregunta ("Which button feels the most real? 👇").
INTERACCIÓN: sumar a targets.md cuentas de retro gaming / setups handheld / iPhone gaming (1.000-200.000 seguidores, activas) y comentar con el mismo criterio de la sección 5.


## 11. FÓRMULA VIRAL v3 (análisis 28-nov-2026) — REEMPLAZA a 4.2 donde contradiga
Fuente: reel de bigshortmedia (busca un reel viral de tu nicho y haz el tuyo con ese formato) + búsqueda real en IG "apple watch game" (28-nov).
Qué funciona en nuestro nicho: estebanns4252 juego retro en la muñeca, 58K likes (video POV real, nostalgia, pregunta en el caption); kolden2001 "Paint ... on Apple Watch · Part 1", 80K (POV, dedo tocando la pantalla, serie por partes); catsuka, lanzamiento indie, 11K; amelievonb "juego de la viborita en tu Apple Watch, te enseño a descargarlo", 3,6K (ES). Qué NO funciona: capturas planas, trailers y posts de estudios (1-20 likes).
1. OUTLIERS cada lunes: IG explore/search/keyword ("apple watch game", "juegos apple watch", "watch games") + búsqueda de TikTok. Anota en content/outliers.md los 5 con más likes en relación con los seguidores del autor: gancho, formato, duración. Se copia el FORMATO, nunca el video, el audio ni el texto (resubir contenido ajeno = copyright, e IG baja el alcance de lo no original). Nunca nombrar juegos ni marcas de terceros en nuestros textos.
2. FORMATO PRINCIPAL = POV DE MUÑECA: debe verse como un reloj real en una muñeca grabado con el celular, con NUESTRO juego en pantalla desde el segundo 0.
   A (mejor): clips crudos grabados por Julio en content/pov/ (10-20 s).
   B: clip de Gemini "handheld phone POV of a hand wearing an Apple Watch Ultra, the watch screen is solid pure green #00FF00, natural daylight, realistic" + gameplay real incrustado con: python3 _tools/pov_composite.py pov.mp4 gameplay.mp4 salida.mp4 [inicio_s] (probado 28-nov). Etiqueta IA ON. Revisar que la mano y el reloj se vean naturales; si no, regenerar.
3. GANCHO: una línea grande arriba, curiosa o de reto: "Un campeonato de karts... en mi reloj", "Una copa entera sin frenar", "Mi reloj tiene un jefe final", "El juego más relajante de mi muñeca".
4. SERIES "Parte 1, 2, 3...": retos con continuación (ej. "Día 1 intentando ganar la copa sin frenar"); terminar con "Parte 2 mañana". Las series hacen que sigan la cuenta.
5. CAPTION: pregunta fácil ("¿Qué piloto eliges?") + "Comenta KART (STAR / POPPY / EMU) y te mando el link". Responder TODOS los comentarios con la palabra en < 2 h: respuesta pública corta y distinta + DM con ariagames.dev/go solo a quien escribió la palabra (máx. 30 DM/día, texto variado). Si la cuenta está restringida: solo respuesta pública.
6. Duración 7-15 s, en loop (el final empalma con el inicio).
7. Auto-DM: ManyChat (plan gratis, API oficial de Meta) cuando Julio lo conecte con su login. Alternativa open source: OpenReply (github.com/diwenne/openreply, MIT, API oficial) — requiere servidor y app de Meta. PROHIBIDO usar bots de follow/like/unfollow o comentarios automáticos (InstaPy, instabot y similares): rompen las reglas de Instagram; la cuenta ya estuvo restringida.

## 12. PLAN SEGUIDORES (Julio aprobó "sí a todo", 29-nov-2026) — se suma a la sección 11
Diagnóstico 29-nov: 67 seguidores / 622 seguidos; reels de 1-4 likes. Causas: proporción seguidos/seguidores, restricción reciente y mezcla de temas.
1. SOLO JUEGOS en @ariagames.app: Poppy Pop, STAR Ace, Kart Watch GP y los emuladores ARIAemu / ARIAemu 3D. NUNCA publicar WorkCare, AriaNotes, ARIAfiles, Cachai, ARIAmouse ni otras apps aquí (29-nov se quitaron de la cuadrícula 6 posts de esas apps).
2. 2 REELS AL DÍA en IG: uno normal y otro como "reel de prueba" (opción Trial: lo muestra primero a no seguidores) con otro gancho. Mismo archivo en TikTok SOLO si la sesión es @ariagames.app.
3. DEJAR DE SEGUIR de a poco: máx. 20 por día, cuentas que no sean de Apple Watch / gaming / indie dev / creadores que nos respondieron, hasta llegar a ~150 seguidos. Nunca más de 20 en un día.
4. CREADORES: 5 DM nuevos por día (máx.) a creadores de Apple Watch / gaming móvil / indie de 5K-50K seguidores, personalizados (mencionar un video concreto suyo), ofreciendo el juego completo gratis y un post colaborativo (Collab). Sin presión, sin links en el primer mensaje, sin copiar/pegar el mismo texto. Registrar en content/creators.md (cuenta, fecha, respuesta). Seguimiento único a los 4 días.
5. PRIMEROS COMENTARIOS: cada corrida, buscar 3-5 reels de Apple Watch con < 6 h y buen ritmo de likes (explore/search/keyword "apple watch") y dejar un comentario genuino entre los primeros.
6. SORTEO: pendiente de que Julio inicie sesión en App Store Connect para generar códigos (juego completo). Formato: "Sigue a @ariagames.app + comenta tu juego favorito; 10 ganadores", bases en el caption (fechas, cómo se elige, que Instagram no patrocina el sorteo), sin pedir dinero ni datos.
7. Nunca comprar seguidores ni usar bots de follow/like.

## 13. PÚBLICO PRINCIPAL EE.UU. + INGENIERÍA INVERSA DE HOLO / ARCADS / APPS UGC (29-nov-2026)
Julio: la mayoría de las descargas (App Store Connect) son de EE.UU. → todo se hace para público de EE.UU.
1. INGLÉS SIEMPRE (texto en pantalla, caption, hashtags, comentarios a cuentas de EE.UU.). Gameplay grabado con la app en inglés: lanzar en el simulador con `-AppleLanguages "(en)" -AppleLocale en_US` para que el juego no muestre textos en español.
2. HORARIO DE EE.UU.: preparar en la corrida de la mañana y PROGRAMAR la publicación en IG ("Programar contenido" en el paso del caption): reel A a las 12:30 ET (14:30 Chile) y reel B (reel de prueba) a las 19:00 ET (21:00 Chile). TikTok igual cuando la sesión sea @ariagames.app. (Chile UTC-3, ET UTC-5 en invierno de EE.UU.: 2 h menos.)
3. GRABA 1 VEZ, PUBLICA N GANCHOS (lo que hacen las apps de UGC con IA): con `python3 _tools/pov_variants.py IMG GAMEPLAY MUSICA salida --hooks "A|B|C" --mid "..." --cta "Part 2 tomorrow" --tag "<Juego> on Apple Watch"` se generan variantes con el mismo cuerpo y distinto gancho/tramo de música. Publicar la mejor como reel normal y otra como reel de prueba; la que más retenga (ver Estadísticas a las 24 h) se itera. Nunca subir dos veces el mismo archivo.
4. CARRUSELES / SLIDESHOWS (formato que más descargas da a apps en TikTok Photo Mode y carruseles de IG): 1 por semana mínimo, 5-8 láminas 1080x1350 con texto grande y una idea útil por lámina, última lámina con CTA ("Follow for Part 2" / "Free on the App Store, link in bio"). Optimizar para GUARDADOS y comentarios. Ideas: "5 things your Apple Watch can do that you didn't know" (la última: juegos), "Ranking every Poppy Pop boss", "Kart Watch GP racers ranked by speed".
5. GANCHOS EN INGLÉS (probados en el nicho): "Can I beat level X without losing?", "POV: your wrist is a racetrack", "This game lives on my wrist", "Nobody believes this runs on an Apple Watch", "Part 1: ...", "Rate this boss 1-10". Una línea, curiosidad o reto, nada de logo al inicio.
6. CTA de comentarios en inglés: "Comment POPPY / KART / STAR and I'll send you the link" + pregunta fácil.
7. Lo que hacen Holo/Arcads y NO copiamos: avatares/actores IA presentados como personas reales, comprar vistas, pagar creadores por vista sin OK de Julio, varias cuentas nuevas en paralelo, contenido duplicado en masa.

## 14. A QUIÉN APUNTAMOS (29-nov-2026) — define ganchos, cuentas objetivo y creadores
Núcleo: adultos de EE.UU. de 18-34 con Apple Watch reciente (Kart pide Series 10+, STAR Ace Series 8+, Poppy Series 7+: dueños de relojes nuevos, con poder de compra). 15-17 = secundario: comparten y comentan mucho, pero compran poco (compras con permiso de los padres) y muchos tienen relojes antiguos. Nunca escribir DMs a creadores menores de edad.
Por juego:
- Poppy Pop → mujeres 18-34, comunidad "cozy games" (#cozygames, #cozygamer, #applewatchgames). Ganchos tiernos/relajantes, retos de nivel, jefes adorables.
- Kart Watch GP y STAR Ace → hombres 18-34 gamers + 25-40 nostálgicos de las consolas de los 90 (sin nombrar marcas). Ganchos de reto, velocidad, "nobody believes this runs on a watch".
- ARIAemu / ARIAemu 3D → comunidad retro handheld 20-40.
Cuentas objetivo (targets.md y creators.md): creadores de EE.UU. de Apple Watch tips, cozy games, retro handheld, iPhone gaming / App Store finds, tech lifestyle. 5K-50K seguidores, que publiquen al menos 2 veces por semana.

## 15. DATO TIKTOK (29-nov-2026)
El mejor post de la marca es de TikTok: "Your Apple Watch can do THIS? 🚀" (STAR Ace, 24-oct) = 16K vistas / 572 likes; el resto 150-400 vistas. TikTok es el canal principal: publicar SIEMPRE ahí (sesión @ariagames.app) y programar con TikTok Studio ("Programación", etiqueta "Contenido generado por IA" ON). Reutilizar el gancho "Your Apple Watch can do THIS?" y su estructura (asombro + juego completo en la muñeca) en variantes con pov_variants.py, en todos los juegos.

## 16. ARIA (presentadora IA) — match 100% EE.UU. (29-nov)
- Cara fija: "Aria" (Gemini, pelo turquesa, capucha crema). Voz: edge-tts en-US-AvaNeural (gratis, +6%). Script: _tools/ en content/2026-11-29/aria/build_aria.py (Aria arriba, gameplay nuevo abajo, subtitulos PNG por cue, ffmpeg sin libass/drawtext).
- Guion: gancho en 2 s ("Okay, wait. Your Apple Watch can do THIS?"), ingles coloquial de EE.UU., precio en USD ("one ninety-nine"), cierre "Comment POPPY/STAR/KART and I'll send you the link". Sin referencias a Chile. Etiqueta IA ON siempre (Aria es personaje IA).
- Labios animados: SadTalker en Colab (cuaderno _aria_tmp/aria_lipsync.ipynb) pendiente de que Julio apruebe ejecutarlo; mientras tanto cara estatica con leve movimiento.
- Publicar 12:30 / 19:00 ET. No reutilizar clips de gameplay. Borrar _aria_tmp del repo cuando termine.

## 17. Analisis de mercado EE.UU. + casos de exito (29-nov)
- Cal AI (~$30M 2025, 18 meses a $50M ARR): demo del producto visible en 3 s y entendible SIN audio en ~7 s; creadores en camara, estilo lo-fi nativo, no anuncio pulido; funnel ~500 DMs -> 50 respuestas -> 10 posts; creadores de nicho (lifestyle, estudiantes, tech), no solo fitness.
- Stronger ($600K ARR): un formato ganador de 6 s repetido ~300 veces con micro-variantes (fondo, gancho, texto); sonido firma; fundadores en camara y rostro "algo crudo y autentico" gana a lo pulido; responder comentarios con video; estudiar formatos de otras industrias y adaptarlos.
- Aplicado: host realista (Aria, mujer ~25-28, EE.UU.) para Poppy Pop/cozy; segundo host masculino ~25-30 para STAR Ace/emuladores; formato fijo "gancho 2 s + demo watch visible + CTA comentar" con micro-variantes; respuestas en video a cada comentario; sonido firma por juego. Copiar mecanica, NO identidad ni contenido de nadie.

## 15. Visibilidad por plataforma (29-nov-2026)
- IG: señales = tiempo de visualización, likes por alcance, sends por alcance; originalidad y recencia. Hashtags 3-4 (no suben alcance); palabras clave en caption y texto en pantalla; sin logos de otras apps; Trial Reels para probar ganchos; 6 h entre reels.
- TikTok: gancho en 3 s, 8-15 s en loop, 2-3 palabras clave en caption + 3-5 hashtags; gancho "Your Apple Watch can do THIS?" rinde mejor; responder comentarios en la 1ª hora y fijar uno propio con pregunta.
- Facebook: solo reel original nativo sin marca de agua, en página ARIAgames si existe (no crear páginas).
- Caption: gancho con palabra clave + pregunta que invite a enviar a un amigo + Link in bio.
- Comentarios en targets: <48 h, 1-2 frases concretas, sin links, cuentas 5K-100K de EE.UU.
- Métricas: % vistas de no seguidores, sends, guardados, tiempo medio; repetir el ganador (3x promedio).

## 16. LinkedIn y conversión a compras (29-nov-2026)
- LinkedIn (terceros, no confirmado por LinkedIn): comentarios, tiempo de lectura y velocidad en 30-60 min; carruseles 8-12 láminas; sin link en el cuerpo; 1-3 hashtags; perfil personal > página. Martes y jueves; borrador en content/linkedin_queue.md y aviso a Julio, sin publicar sin su OK. LinkedIn SOLO productividad (ARIAnotes, ARIAfiles); nada de juegos, emuladores, WorkCare ni Cachai.
- Compras: CTA "Free on the App Store, link in bio"; palabra clave en comentarios → DM con enlace; medir toques al enlace y descargas en ASC (sesión de Julio) contra cada reel.

## 18. RUTINA ARIA (presentadora IA) — integrada a la tarea diaria (29-nov)
- SIEMPRE LA MISMA PERSONA: Aria (foto canonica content/aria/ARIA_CANON.jpg, mujer realista ~28, pelo castaño ondulado, hoodie gris, audifonos). Presenta TODOS los juegos (Poppy Pop, STAR Ace, emuladores). Nunca otra cara: la repeticion crea conexion. (El presentador hombre queda descartado.)
- FRECUENCIA: lunes, miercoles y viernes, 1 reel de Aria ADEMAS de los 2 reels POV diarios. Resto de dias solo POV. Si hay poco uso semanal (guard 75%), omitir Aria primero.
- OBLIGATORIO: Aria debe MOVERSE y HABLAR con labios sincronizados. NO publicar versiones con foto estatica. Metodo: Gemini > + > Crear video, formato Vertical, subir ARIA_CANON.jpg como referencia (file input via find + file_upload desde ~/Downloads staged), prompt con el dialogo exacto entre comillas (Veo habla con labios sincronizados), clips de 8 s, 2 clips por reel; unir con ffmpeg + gameplay NUEVO + tarjeta final (content/aria/build_aria_template.py). Si Veo falla: avisar a Julio (no publicar foto fija).
- GUION (ingles de EE.UU., 35-45 palabras, exacto): gancho 2 s "Okay, wait. Your Apple Watch can do THIS?" > que es el juego en 1 frase > 1 beneficio > "Free to download on the App Store" (precio: "In-App Purchases", NUNCA decir $1.99 ni serie minima; solo "Apple Watch") > "Comment POPPY/STAR/EMU and I'll send you the link!". Subtitulos grandes. Etiqueta IA ON siempre.
- Julio revisa el primer video de cada formato antes de publicar; los siguientes con el mismo formato pueden publicarse solos.
- REGLA JULIO (29-nov): videos de Aria / presentadores IA SOLO en Instagram y TikTok. NUNCA en LinkedIn ni en Facebook (FB share siempre OFF).
- FORMATO MINI PODCAST (29-nov, en desarrollo): 2 presentadores fijos (Aria + presentador hombre, siempre los mismos; foto canonica duo en content/aria/) conversan 25-35 s sobre las apps: usos, desafios ("who beats level 12?"), promocion, respuestas a comentarios. Inspiracion de mecanica: duo hombre+mujer de canales tech grandes (energia alta, reacciones, gancho fuerte); NO copiar identidad ni contenido. Los videos de duo requieren revision de Julio la primera vez.
- REGLA JULIO (29-nov): Aria y Max son AMIGOS (no pareja). Nunca abrazados, tomados de la mano ni en contacto; siempre con espacio entre ellos, tono de amigos que bromean. Foto canonica duo debe mostrar distancia (cada uno en un extremo del sillon o de pie con mesa de cafe en medio).
- REDES para videos Aria/duo (29-nov, Julio): Instagram + TikTok + YouTube (Shorts y, cuando haya, videos largos). Canal YouTube = "canal tech" de ARIAgames (propuesta de valor): mini podcast de 2 amigos (Aria y Max) sobre tecnologia, Apple Watch, apps y juegos. Subtitulo de canal en la intro (ej. "ARIAgames Tech · Apple Watch games, apps & the tech behind them"). NUNCA LinkedIn ni Facebook. Crear/usar canal YouTube requiere que Julio confirme cuenta/nombre (no crear cuentas sin permiso).
- REGLA CLAVE guiones: no mencionar precio fijo ni serie minima del Watch (STAR Ace corre en Series 8, Poppy en 7). Decir solo 'Apple Watch' y 'free to download'.

## Hashtags (US, EN) — basados en volumen real de IG (medido 2026-11-29)
MUERTOS (no usar): #applewatchgames (100+ posts), #applewatchapp (1K), #madewithswift (100+), #applewatchfaces (19K, otro tema)
Volumen real IG: #applewatch 7.7M · #smartwatch 5.7M · #gamedev 3.6M · #indiegame 2.8M · #mobilegaming 2.7M · #retrogaming 6.9M · #appstore 1.4M · #indiegames 1.3M · #arcadegames 963K · #indiegamedev 949K · #cozygames 377K · #puzzlegames 228K · #applewatchultra 211K · #iosgames 203K · #watchos 72K · #spaceshooter 20.5K · #mobilegamingusa 16.9K · #iosgamesusa 14.5K · #appstoregames 15.2K
Receta (10-11 por post): 2-3 gigantes + 4-5 medios (200K-1M) + 2-3 nicho (<100K) donde se puede ser top.
STAR Ace: #applewatch #applewatchultra #watchos #iosgames #mobilegaming #indiegame #indiegamedev #gamedev #spaceshooter #arcadegames #smartwatch
Poppy Pop: #applewatch #applewatchultra #watchos #cozygames #puzzlegames #iosgames #mobilegaming #indiegame #gamedev #smartwatch
Ep. Aria&Max: #applewatch #applewatchultra #watchos #iosgames #mobilegaming #indiegame #gamedev #cozygames #puzzlegames #spaceshooter #smartwatch
Etiquetas @: NO @apple ni marcas grandes (spam / insinúa respaldo). Sí creadores chicos cuando respondan.

## 19. VENTAS Y DINERO (30-nov-2026) — se suma a todo lo anterior
Meta: más descargas -> más compras -> más US$. Línea base (ASC 27-oct a 26-nov): 265 descargas, 3 compras, US$25,63; STAR Ace = 42% de las descargas. IG 30 d: 41 posts, 41-197 vistas, 0 guardados, 7 compartidos (detalle: Project claude/metricas_reels_ig_2026-11-30.md).
1. Semana 30-nov a 3-dic (Cyber Week): STAR Ace Full Game a US$0,99 hasta el 3-dic. En esos días al menos 1 de los 2 reels diarios es STAR Ace con gancho de urgencia ("50% OFF, ends Dec 2") en texto en pantalla y caption, y historia diaria con sticker de link. El 3-dic quitar toda mención de la oferta (vuelve a US$1,99).
2. Ajustes por métricas: gancho POV + pregunta, pero escena y clip distintos cada video (repetir el mismo reel con otro piloto bajó de ~160 a ~70 vistas); mezclar el gancho de Kart (alcance) con la historia de Poppy (retención); apps de utilidad abren con el problema en 3 s, no con funciones; CTA "mándaselo a quien chocaría primero" (medir compartidos) y no repetir "Comenta PALABRA" si no da comentarios.
3. Reparto: ~60% STAR Ace (la que más descarga), 25% Kart, 15% Poppy/emuladores hasta que 1.2.8 esté publicada.
4. Cada lunes anotar en growth_log: descargas e ingresos por app (ASC), compras in-app y reel que más sumó; el número final es US$ semanales vs. la base de US$25,63/mes. Si Windsor/Instagram está disponible, sacar de ahí vistas, alcance, skip y compartidos por reel.
5. Sin gasto: nada de anuncios ni herramientas de pago sin OK de Julio.

## 20. Swipe del mes (21-dic-2026) — ganchos para la semana de Navidad
Ver ~/.claude/instagram/swipe.md y claude/swipe_del_mes_2026-12-21.md. Usar: Poppy "Nobody at Christmas dinner noticed I was playing this"; Kart texto "Your wrist just became a racetrack" + CTA "Send this to your player 2"; STAR Ace "2000s handheld games, but on your wrist"; serie "3 cozy games that aren't on your phone, part N".
