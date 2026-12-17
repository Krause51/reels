# Bibliothek bastianaue.com – Übersetzungen nachholen und PDFs bauen

Dieser Branch `bibliothek` im Repo Krause51/reels ist der Arbeitsstand. Alles, was ein Lauf erledigt, wird hier sofort committet und gepusht, damit ein späterer Lauf dort weitermacht.

## Stand
- `texte/<sprache>.json`: die Bibliothek je Sprache (Liste von Einträgen `{"slug","de","titel","unter","teile":[["p","…"],…]}`; `de.json` hat kein Feld `de`). Reihenfolge ist in allen Sprachen gleich, Index = Nummer (NR).
- `de.json` ist die neue deutsche Fassung (599 Einträge). `en`, `fr`, `pt` sind bereits fertig (599 Einträge).
- `status.json`: `geaendert` = die 163 NR, die neu übersetzt werden müssen (NR 598 ist der neue Text „Als das Watt gefror“ und muss angehängt werden). `nur_untertitel`: bei NR 185 und 424 nur den Untertitel neu übersetzen (deutsch steht dort). `offen` = Sprachen, die noch fehlen; `fertig` = erledigt.
- `pakete/paket01.txt … paket10.txt`: die 163 deutschen Texte, in 10 Paketen.
- `pdf/bau.py` + `pdf/fonts/`: PDF-Bau (WeasyPrint). Erwartet die Schriften unter `/home/claude/fonts/m/` und eine JSON `{sprache: [einträge]}` in der Umgebungsvariable `BA_JSON`. Aufruf: `python3 bau.py <sprache> 0 <ausgabe.pdf>`.

## Übersetzungsauftrag (für jede offene Sprache)
Gib je Paket einem Helfer (Agent, Modell sonnet) diesen Auftrag, in der Zielsprache formuliert:
- Literarische Übersetzung höchster Qualität aus dem Deutschen: elegant, präzise, still, mit Rhythmus und Melodie, wie von einem großen Prosaautor der Zielsprache. Jedes Bild, jede Geste, jedes Detail, jeden Namen und Ort und genau die Absatz- und Dialogstruktur behalten.
- Nichts hinzufügen, erklären, abschwächen oder zusammenfassen. Nie eine Moral oder Sentenz. Schlüsse so zurückhaltend wie im Deutschen.
- Typografie der Zielsprache (z. B. es/it: «…», nl: „…“ oder ‘…’, ru: «…», ja: 「…」, zh: “…”, hi: “…”, ar: «…»). Kursiv *…* genau wie im Deutschen.
- Titel: ein ruhiges Bild, natürlich in der Zielsprache. Untertitel in der Form „Ein X und ein Y“ in der Zielsprache. Titel und Untertitel ohne gemeinsames Wort.
- Eigennamen und Orte bleiben.
- Ausgabe: JSON-Liste in Paketreihenfolge `{"nr":<int>,"titel":"…","unter":"…","teile":[["p","…"],…]}`, gleiche Absatzzahl wie das Deutsche; mit python3 prüfen.
- Bei Japanisch, Chinesisch, Hindi und Arabisch zusätzlich: vorhandene Texte derselben Sprache in `texte/<sprache>.json` als Stilvorbild ansehen.

## Zusammenführen je Sprache
Lade `texte/<l>.json`. Für jede NR < 598 aus den Ergebnissen: `titel`, `unter`, `teile` ersetzen (`slug` und `de` bleiben). NR 598 als neuen Eintrag anhängen: `slug` aus dem übersetzten Titel (Kleinbuchstaben, ASCII-Transliteration, Bindestriche; bei ja/zh/hi/ar/ru eine sinnvolle lateinische Transliteration, eindeutig), `de` = `"als-das-watt-gefror"`. NR 185/424: nur `unter` übersetzen. Prüfen: 599 Einträge, slugs eindeutig, gültiges JSON. Dann `status.json` aktualisieren (Sprache von `offen` nach `fertig`), committen und pushen. Erst dann die nächste Sprache.

## PDFs (erst wenn `offen` leer ist)
`mkdir -p /home/claude/fonts/m && cp pdf/fonts/* /home/claude/fonts/m/`. JSON bauen: `{l: json.load(texte/l.json) for l in 12 Sprachen}` → `/tmp/alle.json`, `BA_JSON=/tmp/alle.json`. Für alle 12 Sprachen `python3 pdf/bau.py <l> 0 pdf/out/Bastian-Aue-Texte-<L>.pdf` (L = Sprachkürzel in Großbuchstaben, z. B. DE, EN), höchstens 2 gleichzeitig. Für ja/zh werden die Systemschriften „Noto Serif CJK JP/SC“ gebraucht (`fc-list | grep CJK`; fehlen sie: `apt-get install -y fonts-noto-cjk` versuchen). Jede PDF öffnen/prüfen (Seitenzahl > 500, erste Seiten mit pdftoppm ansehen). Dann committen und pushen und in `status.json` `"pdf": "fertig"` setzen.

## Nicht tun
Nichts auf bastianaue.com hochladen, nichts im WordPress ändern, keine Mails, nichts außerhalb dieses Branches. Das Einspielen ins Texte-Plugin und das Hochladen der PDFs erfolgt später in einer Sitzung mit Bastian.
