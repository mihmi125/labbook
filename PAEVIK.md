# PAEVIK – LabBook / Juhend 1


Liikmed: A = Mihkel  B = Siim
Eesmärk: Django + MySQL tehniline alus (broneerimisloogikat veel pole).


## Tööjaotus


| kuupäev | tegevus | driver | navigator | kes kontrollis | tulemus |
|---|---|---|---|---|---|
| 24.11.2026 | Ülesanne 1: arhitektuur | A | B | B | |
| 24.11.2026 | Ülesanne 2: projekti alus, .gitignore | A | B | B | |
| 24.11.2026 | 3. MySQL (mõlemal masinal) | A+B | A+B | | |
| 24.11.2026 | 4. .env, settings.py, ühenduse test, migrate | B | A | A | |
| 24.11.2026 | 5. home-vaade ja katsed 1–3 | A | B | B | |
| 24.11.2026 | 6. KONTROLL.md, PAEVIK.md, commit | B | A | A | |
| 24.11.2026 | 6.4 GitHub push (A); klooni ja käivita (B) | A / B | B / A | | |


## Arhitektuur


![Praegu](docs/praegu.png)
![ORM-iga](docs/parast.png) 


Miks monoliit (3–5 lauset): Valisime monoliidi kuna see on üks suur koodi baas, mitte palju väikeseid üheskoos.
Monoliitti on kergem arendada ja vajab vähem algelist seadistust.
See sobib paremini väiksematele projektidele.



## Katsed (ennustus → muudatus → tulemus → selgitus → taastamine)


### Katse 1 – INSTALLED_APPS
Ennustus (enne katset): Annab errori.

Tulemus: Midagi ei muutunud.

Selgitus: INSTALLED_APPS ütleb Djangole, et core kuulub projekti (mudelid, migratsioonid, admin, mallid). URL-i ja vaate leidmiseks seda ei vaja, sest config/urls.py impordib core.urls otse. Mõju hakkab paistma alles siis, kui core-s on mudelid ja migratsioonid.

Taastatud: [x]
### Katse 2 – URL-i eemaldamine
Ennustus: Ei kuva lehte enam.

GET / staatus ja kuva: Nägime Django tervituse lehte.

Selgitus: Kui projekti URL-ide hulgas on alles ainult admin/, näitab Django aadressil / DEBUG-režiimis oma tervituslehte, mitte viga. Muude aadresside jaoks seda erandit ei ole.

Taastatud: [X]
### Katse 3 – olematu URL
Ennustus: Annab vea 404.

Staatus (404?) ja / uuesti (200?): Tekkis viga 404.

Selgitus: Tervitusleht on erand ainult aadressil /. Mis tahes teine tundmatu aadress annab tavalise 404.
## Probleemid ja lahendused
- Probleemid puuduvad.


## Isiklikud selgitused (MySQL + Django ühendamine)
A: Django ühendub MySQL-iga mysqlclient draiveri, settings.py (DATABASES) seadete ja .env-st (python-dotenv) laetud parooli abil. import MySQLdb kontrollib vaid draiverit – tegelikku ühendust tõestab Django shellis päring SELECT DATABASE(), CURRENT_USER().

B: Django loob MySQL-iga ühenduse mysqlclient-draiveri, settings.py (DATABASES) sätete ja .env-failist (python-dotenv) võetud parooli abil. Kui import MySQLdb testib vaid draiverit, siis reaalse ühenduse toimimist näitab Django shellis tehtav päring SELECT DATABASE(), CURRENT_USER().
## Vastused küsimustele (oma sõnadega)
- Miks ei tähenda eraldi MySQL-server mikroteenust?
    Mikroteenus on eraldiseisev väike programm, millel on üks kindel ülesanne ja oma andmed. MySQL on aga lihtsalt koht, kus andmeid hoitakse. Kogu meie rakendus on ikkagi üks suur Django projekt, mis pannakse tööle ühe tervikuna.

- Mille poolest erinevad config ja core?
    Config on projekti tasand, Core on rakendus.

- Miks ei lisata .venv ega .env Giti?
    .venv on suur ja masinaspetsiifiline ning selle saab requirements.txt-ist uuesti luua. .env sisaldab paroole ja SECRET_KEY-d. GitHubi sattudes lekiksid need kõigile, kellel on repositooriumile ligipääs.

- Miks ei saa avalehe HTTP 200 põhjal järeldada, et andmebaasiühendus töötab?
    Home kuvab ainult teksti mida andtakse, ning ei tee andmebaasipäringuid. Ühenduse saab tõestada Django shellis.

- Mis vahe on rakenduse registreerimisel INSTALLED_APPS loendis ja URL-i lisamisel?
    INSTALLED_APPS ütleb Djangole, et rakendus on projekti osa. URL-i lisamine ütleb, millisel aadressil milline vaade vastab. Need on eraldi asjad.

- Miks ilmus eemaldatud avalehe URL-i korral tervitusleht, kuid /puuduv aadressil 404?
    Kui / jaoks pole vaadet ja alles on ainult admin/, näitab Django DEBUG=True korral oma tervituslehte, aga ainult aadressil /. Tundmatule aadressile nagu /puuduv ei kehti see erand ja vastus on tavaline 404.

- Miks kasutab rakendus eraldi MySQL-i kasutajat?
    Vähima õiguse põhimõtte pärast: labbook_user pääseb ainult andmebaasi labbook ja root-konto jääb rakendusest eemale. Kui parool lekib, saab ründaja ligi ainult sellele ühele andmebaasile, mitte kogu serverile.



## Juhend 2 – SSR kataloog


### Ülesanne 1: miks Django
Django sobib õppeprojekti jaoks, sest sellel on valmis URL-ide suunamine, mallisüsteem, ORM ja arendusserver, nii et saame keskenduda rakenduse loogikale, mitte raamistiku kokkupanemisele. Projekti ja rakenduste struktuur on selge ning sobib kahele inimesele paralleelseks tööks. Sama projekt toetab nii serveripoolset renderdamist kui ka hilisemat API-d ja MySQL-i ühendust.


### Panusetabel
| etapp | driver | navigator | muudatuste ülevaataja | tehtud kontroll | järeldus |
|---|---|---|---|---|---|
| 1: base kataloog (3 vahendit) | A | B | B | python manage.py check ilma vigadeta; /resources/, / ja /admin/ töötavad | Kolm vahendit kuvatakse, kood sobib ühendamiseks |
| 2: asukohad, koguarv, tühi loend | B | A | A | check ilma vigadeta; /resources/ näitab nelja vahendit ja "Vahendeid kokku: 4" | Kuvatakse nimi, kategooria ja asukoht; tühja loendi käsitlus töötab |


### Uurimiskatse – tühi loend
- Ennustus: leht näitab "Vahendeid kokku: 0" ja teksti "Vahendeid pole."
- Muudatus: vaates ajutiselt resources = []
- Tulemus: leht näitas "Vahendeid kokku: 0" ja "Vahendeid pole."
- Selgitus: tsükkel {% for %} ei leia ühtegi elementi, seetõttu täidetakse {% empty %} haru. Mall on sama, muutus ainult vaate andmed.
- Taastatud: [x] Neli vahendit tagasi, "Vahendeid kokku: 4".


### Network
- Headers kaader tõendab: päring oli GET /resources/, vastus 200 OK ja Content-Type text/html; charset=utf-8.
- Response kaader tõendab: vahendite nimed on juba HTML-i <li> elementides ja mallimärke pole, seega HTML valmistati serveris (SSR), mitte brauseris.


### Vastused küsimustele
1. Päringu teekond /resources/ kuni HTML-vastuseni: brauser saadab GET /resources/. config/urls.py include("catalog.urls") suunab selle catalog/urls.py-sse, mis valib vaate resource_list. Vaade koostab Pythoni loendi ja kutsub render(), mis laeb malli catalog/resources.html ja täidab selle loendiga. Valmis HTML tagastatakse vastusena (200, text/html) ja brauser kuvab selle.
2. Network Headers näitab, et päring ja vastus olid õiged (GET, 200, text/html). Response näitab, et vastuse sisu on valmis HTML, kus andmed on juba sees. Koos tõendavad nad SSR-i.
3. Django mallisüntaks ({% for %}, {{ resource.name }}) on juhised serverile. Renderdatud HTML-is on need asendatud tavaliste elementidega, nt <li>FortiGate 60E (Võrguseade), Ruum 421</li>. Brauser mallimärke ei näe.
4. Vahendite muudatused ei salvestu MySQL-i, sest andmed on vaates Pythoni loendis. Mudeleid ja migratsioone pole veel tehtud. Loendi muutmine koodis muudab ainult selle koodi, mitte andmebaasi. Järgmistes etappides ühendame kataloogi päris mudelitega.
5. core ja /admin/ peavad alles jääma, sest Juhend 1 avaleht / ja haldusliides /admin/ on juba töötavad osad. Uus catalog ei tohi neid lõhkuda, ja projekti URL-id kogutakse config/urls.py-s kokku.


## Juhend 3 – REST API ja CSR

### HTTP katsete tabel
| meetod | URL | staatus | Content-Type | järeldus |
|---|---|---|---|---|
| GET | /api/demo/resources/ | 200 OK | application/json | JSON massiiv nelja vahendiga (id, name, category, location) |
| POST | /api/demo/echo/ (tekst "Tere, API!") | 200 OK | application/json | Vastus {"received": "Tere, API!"}, midagi ei salvestata |
| POST | /api/demo/echo/ (tühi message) | 400 Bad Request | application/json | Veateade {"message": ["Sisesta mittetühi tekst."]} |
| GET | /api/demo/unknown/ | 404 Not Found | text/html; charset=utf-8 | Django vigaleht, sisu sõltub DEBUG seadistusest |

### SSR/CSR võrdlus
| võrdlus | SSR: /resources/ | CSR: /resources/csr/ |
|---|---|---|
| Dokumendi HTTP-vastus | HTML sisaldab vahendite nimesid | HTML sisaldab tühja loendit |
| Lisapäring JSON-i jaoks | pole vaja | GET /api/demo/resources/ |
| Kes tekitab <li>-elemendid? | Django malli renderdamine | brauseri JavaScript (csr.js) |
| Kus on tegelikud andmed esmalt? | serveri dokumendivastuses | API JSON-vastuses |

Networkis näitas SSR-leht ühte dokumendipäringut (GET /resources/, 200, text/html), mille Response sisaldas vahendite nimesid juba <li> elementides. CSR-leht tegi kolm päringut: HTML-dokument /resources/csr/, JavaScript fail /static/catalog/js/csr.js ja fetch/XHR GET /api/demo/resources/ (200, application/json), mille Initiator oli csr.js. View Page Source näitas CSR-i lehel tühja <ul id="resources"></ul>, sest vahendite nimed puuduvad esialgses HTML-is ja lisatakse alles brauseris pärast JSON-i saamist.

### Uurimiskatsed

#### Katse – vigane API aadress
- Ennustus: API päring annab 404 ja CSR-leht näitab veateadet, aga SSR-leht töötab edasi.
- Muudatus: csr.js-s ajutiselt fetch("/api/demo/unknown/").
- Tulemus: Networkis oli API päring 404, CSR-leht näitas teadet "Vahendite laadimine ebaõnnestus: HTTP 404", loend oli tühi. SSR-leht /resources/ näitas edasi nelja vahendit.
- Selgitus: fetch ei viska 404 korral ise viga, seepärast kontrollib kood response.ok ja viskab ise vea. See püüab catch ja kuvab #error elemendis. SSR-leht ei kasuta API-t, seega vigane aadress seda ei mõjuta.
- Taastatud: [x] Õige URL tagasi, mõlemad lehed näitavad nelja vahendit.

#### Katse – ühise andmestiku muutus
- Ennustus: muutus catalog/demo_data.py failis jõuab nii SSR- kui ka CSR-lehele.
- Muudatus: ühe vahendi nime ajutine muutmine demo_data.py-s.
- Tulemus: pärast värskendamist oli uus nimi nähtav mõlemal lehel, /resources/ ja /resources/csr/.
- Selgitus: SSR vaade ja API impordivad andmed samast failist, seega ei hoia kumbki oma koopiat ja nad ei lähe lahku.
- Taastatud: [x] Algne nimi tagasi.

### Paaristöö rollid
| etapp | driver | navigator | ülevaataja | järeldus |
|---|---|---|---|---|
| 1: ühised andmed, DRF ja API | A | B | B | Ühine DEMO_RESOURCES, API GET ja POST echo töötavad, curl-testid andsid oodatud staatused |
| 2: CSR-leht, Network-kontroll ja veakäsitlus | B | A | A | CSR-leht kuvab sama nelja vahendit, laadimis-, tühja loendi ja veateade töötavad |

### Küsimus: miks teeb CSR-leht kolm põhipäringut?
CSR-leht teeb kolm päringut: esmalt HTML-i kesta (dokument), siis csr.js faili ja seejärel küsib JavaScript fetch()-iga API-st JSON-i. Vahendite andmed ei ole HTML-is kaasas, seepärast tuleb need eraldi tuua. SSR-i korral renderdab server malli koos andmetega ja saadab valmis HTML-i, nii et eraldi JSON-päringut ega JavaScripti ei ole andmete kuvamiseks vaja.

### Probleemid ja lahendused
- Mõlemat etappi tehti samal ajal eri harudes, mistõttu tekkisid konfliktid failides nagu config/urls.py ja settings.py. Lahendus: A-i haru ühendati esimesena main-i, B uuendas oma haru käsuga git merge origin/main, lahendas konfliktid nii, et mõlema poole read jäid alles, ja alles siis ühendati B-i haru.
- Võimalik viga "Invalid block tag: 'static'": csr.html-i esimesele reale tuleb panna {% load static %}.
- Võimalik viga: /static/catalog/js/csr.js annab 404. Lahendus: runserver taaskäivitada pärast uue static/ kausta loomist.