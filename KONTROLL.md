# KONTROLL – LabBook / Juhend 1


- [x] Django 5.2 käivitub virtuaalkeskkonnast.
- [x] config ja core on loodud ning core registreeritud.
- [x] MySQL-teenus töötab; labbook_user pääseb labbook andmebaasi.
- [x] Django ühenduse päring kinnitab õiget andmebaasi ja kasutajat.
- [x] Migratsioonid on rakendatud MySQL-is.
- [x] Avaleht / tagastab HTTP 200.
- [x] Olematu /puuduv tagastab HTTP 404.
- [x] Kolm ennustuskatset on tehtud ja tööseis taastatud.
- [x] .env ei ole Gitiga jälgitav, .env.example on olemas.
- [x] requirements.txt sisaldab Django, mysqlclient ja python-dotenv.
- [x] PAEVIK.md, pildid ja arhitektuuriskeem on lisatud.
- [x] Git commit on tehtud ja tööpuu puhas.
- [x] Projekt on GitHubis; üksinda töötades enda, paaris töötades ühises repositooriumis.
- [x] Paaristöö korral mõlemad liikmed kloonisid/käivitasid projekti oma masinas.
- [x] Paaristöö korral PAEVIK.md-s on rollivahetused ja iga liikme panus.

## Juhend 2 – SSR kataloog

- [X] config/, core/ ja catalog/ on alles; mõlemad rakendused on registreeritud.
- [X] GET /resources/ tagastab 200 ning kuvab nelja vahendit.
- [X] Vahendite nimi, kategooria ja asukoht kuvatakse mallis.
- [X] „Vahendeid kokku: 4" kuvatakse mallifiltri abil.
- [X] Tühja loendi korral kuvatakse 0 ja „Vahendeid pole."
- [X] Network Headers näitab GET, 200 ja text/html vastust.
- [X] Network Response sisaldab valmis HTML-i; Django mallimärke ei ole.
- [X] .env töötab uues terminalis ja on Gitist välistatud.
- [X] Kõik katses tehtud ajutised muudatused on taastatud.
- [X] PAEVIK.md sisaldab selgitusi ja tõendusmaterjali ning Git commit on tehtud.
- [X] Kahe etapi rollivahetus ja kummagi panus on PAEVIK.md-s kirjas.
- [X] Mõlema etapi kood on üle vaadatud ning GitHubi main-harus olemas.
- [X] Mõlemad meeskonnaliikmed suudavad iseseisvalt näidata SSR-i Network-paneelis.

## Juhend 3 – REST API ja CSR

- [x] Django käivitub; / ja /resources/ töötavad endiselt.
- [x] Ühine DEMO_RESOURCES loend sisaldab nelja vahendit ja asub catalog/demo_data.py failis.
- [x] GET /api/demo/resources/ tagastab 200, JSON-i ja neli vahendit.
- [x] POST echo annab korrektse teksti korral 200 ja tühja teksti korral 400.
- [x] Olematu API aadress annab 404.
- [x] /resources/csr/ kasutab eraldi catalog/static/catalog/js/csr.js faili ja kuvab sama nelja vahendi andmeid.
- [x] CSR kuvab laadimise ajal „Laadin…", tühja loendi korral „Vahendeid pole." ja API vea korral selgitava teate. Malli ID-d #resources, #status ja #error vastavad JS-koodile.
- [x] Networkis on SSR-i puhul valmis HTML-dokument; CSR-i puhul on HTML-, JS- ja JSON-päring. Vajadusel on brauseri lisapäringud eristatud.
- [x] Vigane API URL on taastatud; mõlemad vaated töötavad.
- [x] requirements.txt sisaldab djangorestframework paketti.
- [x] GitHubi Pull Request'id on läbi vaadatud ja ühendatud.
- [x] PAEVIK.md kirjeldab mõlema liikme panust ning kumbki oskab oma sõnadega SSR/CSR erinevust selgitada.