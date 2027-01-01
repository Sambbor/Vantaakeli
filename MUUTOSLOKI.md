# Muutosloki

Kelikeskuksen (tämä sivu) ja Päivystyskirjan muutokset selkokielellä, uusin ensin.

## 4.1.2027: Muutosrivi kertoo myös helpottumisen (mr1)
Samulin päätös 1.1.2027. Koskee Vantaan Tilanne-välilehden yhtä riviä.

**Mitä muuttui**
- Punainen "Heikentynyt"-rivi korvautui rivillä, joka kertoo muutoksen molempiin suuntiin ja aina sen, mikä oli ennen. Esimerkiksi punaisella "Klo 18 jälkeen huonontunut: SEURAA → LÄHDE, alin tie 1,2 → −0,3" ja harmaalla "Klo 18 jälkeen helpottanut: LÄHDE → SEURAA, alin tie −0,4 → 0,9".
- Rivi näkyy, kun vastaus vaihtui, riskin alku siirtyi vähintään puoli tuntia tai alin tie muuttui vähintään 0,5 °C. Vertailu on klo 18:n ja klo 22:n jälkeen näytettyyn vastaukseen.
- Jos vastaus on sama ja yksikin asia huononi, rivi on punainen.

**Milloin punaista riviä ei näy**
- Kun vastaus on EI TARVETTA ja alin tie on yli +2 °C. Pelkkä viileneminen ei ole varoitus.

**Milloin harmaata riviä ei näy**
- Kun "Tilanne rauhoittumassa" näkyy.
- Kun riskitunti on jo ohi ja asemat mittasivat liukasta tai pakkasta. Kylmän tunnin ohimeno ei ole helpottumista.

**Mikä ei muuttunut**
- Vastaus, varjokomento, säännöt v28 ja puhelinviestit.

**Tarkistus (58 yötä, ajot 30 min välein)**
- Rivi näkyi 44 yönä: punainen 38 yönä ja harmaa 20 yönä. Yhtäjaksoisia rivejä oli yötä kohden keskimäärin 2. Väri vaihtui saman yön aikana 14 yönä.

**Palautus**
- Yksi `git revert` mr1-yhdistämisestä laskentasäilössä.

## 1.1.2027: Uusi Tilanne-näkymä Vantaalle (tv2)
Samulin päätös uudenvuodenkierroksella. Koskee vain Vantaan Tilanne-välilehteä.

**Mitä muuttui**
- Koenäkymä (/kaari/) on nyt Tilanne-välilehdellä. Vastaus LÄHDE, SEURAA tai EI TARVETTA tulee varjokomennon tasosta.
- Pois jäivät päätöslaatikko ja sen ruudut, yön aikajana, tilapillerit, kortit, Kriittisimmät asemat ja Viime yö.
- Merkitse suola -painike ja Varjokomento jäivät näkymän alle.

**Mikä ei muuttunut**
- Muut välilehdet, Salo, Herttoniemi, seinänäyttö ja puhelinviestit.
- Vanha laskenta jatkuu taustalla, ja sen päätökset tallentuvat entiseen tapaan. Tallennukseen tulee merkintä päälogiikan vaihdosta.

**Jos näkymä ei lataudu tai vastaus puuttuu tai on yli tunnin vanha**, vanha Tilanne tulee takaisin itsestään.

**Palautus**
- Yksi `git revert` tv2-yhdistämisestä laskentasäilössä.

## 1.1.2027: Naapurin kitka lainataan vain kylmältä tieltä ja ehjältä anturilta (la1, säännöt v28)
Samulin päätös uudenvuodenkierroksella. Koskee Vantaata ja Saloa.

**Miksi**
- Asemalla ilman omaa kitka-anturia käytetään lähimmän aseman kitkaa. 21.11. klo 0.17 Sipoonlahden anturi näytti virheellisesti 0,17, vaikka sen tie oli +1,1 °C. Lukema lainautui Brobölentielle, joka näytti siksi liukkaalta.

**Mitä muuttui**
- Kitka lainataan vain, jos naapuriaseman oma tie on enintään +1 °C eikä sen kitka-anturia ole merkitty vialliseksi.
- Anturi merkitään vialliseksi, kun se näyttää liukasta vähintään neljä kertaa lämpimällä tiellä tai kun aseman kaksi anturia ovat eri mieltä yli kaksi tuntia. Merkintä poistuu, kun anturi toimii taas.
- Veden, lumen ja jään tiedot lainataan kuten ennen. Aseman omalla anturilla mitattu liukkaus ei muutu.

**Tarkistus (Vantaa 2.11. alkaen ja Salo 20.10. alkaen, 6 164 ajoa)**
- Omalla anturilla mitattuja liukkaita lukemia on 4 297 ennen ja jälkeen. Yksikään ei kadonnut.
- Lainattuja liukkaita lukemia poistui 42, kaikki Brobölentieltä (21.11. ja 14.–15.12.).
- Ehdotus muuttui kahdessa ajossa: 21.11. klo 5.21 ja 6.21 "toimenpide" → "ei". Yksi aiheeton puhelinviesti olisi jäänyt tulematta.

**Palautus**
- Yksi `git revert` la1-yhdistämisestä laskentasäilössä.

## 1.1.2027: Vantaalla vain oman urakan suolaus lasketaan suolan kestoon (ou1)
Samulin pyyntö 31.12.2026 ja päätös uudenvuodenkierroksella. Uusi sääntöversio v27. Uudenvuodenkierroksen ohjeessa nimi oli os1.

**Mitä muuttui**
- **Naapuriurakan suola-auto ei enää käynnistä suolan kestoa.** 31.12. klo 7.29 Porvoon urakan auto ajoi Brobölentien aseman ohi suolaus päällä, ja sivu näytti tien suolatuksi. Nyt suolaus lasketaan vain, kun auton suolaamasta reitistä vähintään 30 % tai vähintään 30 km on Vantaan urakan teillä.
- Sama koskee aseman viimeisintä suolausta, suolan kestoa indeksissä, suolatekstiä ja yön jäännössuolaa. Tieto "urakka suolasi" karsi naapurit jo ennestään.
- Digitraffic ei kerro urakkaa, joten se päätellään auton reitistä ja Väyläviraston urakkakartasta.
- **Salo ei muutu**, koska siellä sama auto voi suolata kahta urakkaa.
- Päivystäjän käsin tekemät suolamerkinnät toimivat kuten ennen. Vanhoja rivejä ei muuteta.

**Tarkistus**
- 71 yötä: ei uusia ohi-, myöhässä- tai turhia öitä. Toimenpideajoja on 773 ennen ja jälkeen.
- 31.12.: Porvoon läpiajo jää pois eikä palaa seuraavan vuorokauden ajoissa.
- **Avoin ehto:** ei voitu osoittaa, ettei yksikään oma suolaus poistu, koska Digitraffic säilyttää autojen reitit vain vuorokauden. Kahden joulukuun yön 441 omasta ohiajosta 300 lasketaan varmasti, lopuista ei ole koko reittiä. Samuli päätti ottaa säännön käyttöön silti. Ehto tarkistetaan seuraavasta omasta suolausyöstä.
- Jos naapurin auton reitti katkeaa juuri Vantaan puolella, lyhyt pätkä lasketaan yhä suolaukseksi.

**Palautus**
- Yksi `git revert` ou1-yhdistämisestä laskentasäilössä.

## 1.1.2027: Koenäkymä sanoo "Heti", kun pakkastielle sataa vettä (hs1)
Samulin päätös uudenvuodenkierroksella. Muutos koskee vain koenäkymää (/kaari/). Nykyinen sivu, varjokomento ja puhelinviestit eivät muutu.

**Miksi**
- 30.12. illalla näkymä sanoi "Ennen klo 07", vaikka Sipoonlahdella satoi vettä ja tie oli pakkasella.

**Mitä muuttui**
- Jos asema mittaa juuri nyt vesisadetta (vähintään 0,05 mm tunnissa) ja saman aseman tie on enintään 0,0 °C, LÄHDE-vastauksen aika on "Heti". LÄHDE, SEURAA ja EI TARVETTA eivät muutu.

**Tarkistus (58 yötä 2.11. alkaen ja yö 30.–31.12.)**
- Vastaus ei muuttunut yhdessäkään 2 819 ajosta.
- Uusi "Heti" tuli 4 ajoon: 8.12. klo 4.18 ja 4.47 sekä 30.12. klo 20.18 ja 20.48. Niissä ei mitattu liukasta kahden tunnin sisällä.
- 30.12. klo 20.19 ja 21.19 vastaus on nyt "Heti".

**Palautus**
- Yksi `git revert` hs1-yhdistämisestä laskentasäilössä.

## 1.1.2027: Varavahti valvoo keruuta omalla palvelimella (va1)
Samulin päätös uudenvuodenkierroksella. Sivun laskenta, säännöt ja liukkausilmoitukset eivät muutu.

**Miksi**
- 31.12. klo 19 keruun ajastimen palvelin kaatui. GitHub huomasi sen vasta noin tunnin päästä, ja keruu oli poikki iltayöhön asti. Katkosta kertova vahti oli samalla palvelimella, joten puhelimeen ei tullut ilmoitusta.

**Mitä muuttui**
- **Uusi varavahti omalla palvelimella.** Se tarkistaa 10 minuutin välein, että ajastin käynnistää keruita. Jos ajastin on pysähtynyt tai jumissa, varavahti lopettaa vanhan, käynnistää uuden ja lähettää puhelimeen ilmoituksen "Keruun ajastin käynnistettiin uudelleen".
- **Katkoilmoitus siirtyi varavahdille.** Rajat ovat samat kuin ennen: laskenta yli 35 min tai keruu yli 45 min vanha. Samasta katkosta tulee yksi ilmoitus ja toinen, kun keruu toimii taas.
- **Ajastin valvoo varavahtia.** Jos varavahti puuttuu, ajastin käynnistää sen 10 minuutin sisällä.
- **Ajastimen pysäyttäminen tarkoituksella:** pelkkä ajon peruminen ei enää riitä, koska varavahti käynnistää uuden. Poista työnkulku käytöstä: Actions → Keruun ajastin → Disable workflow.

**Tarkistus (simuloitu kello ja GitHub, `vahti/testi.py`)**
- Kaatunut tai jumiin jäänyt ajastin korvautui uudella enintään 15 minuutissa. Keruiden väliin jäi enintään 20 minuuttia.
- Kahta ajastinta ei ollut käynnissä yhtä aikaa yhdessäkään kokeessa.

**Palautus**
- Yksi `git revert` tästä yhdistämisestä. Peru sen jälkeen käynnissä oleva varavahdin ajo Actionsissa.

## 31.12.2026: Koenäkymässä vain yksi aika, ja sade pakkaselle tielle (kn1f)
Samulin pyyntö. Muutos koskee vain koenäkymää (/kaari/). Nykyinen sivu, varjokomento ja puhelinviestit eivät muutu.

**Mitä muuttui**
- **Vain yksi aika.** 30.12. vastaus sanoi "Ennen klo 22", mutta kaari ja syylaatikko näyttivät riskin alkavan klo 21. Nyt aika on aina riskin aikaisin alku, ja se on sama vastauksessa, syylaatikossa ja kaaren merkissä. Jos riski alkaa enintään tunnin päästä, vastaus on "Heti". LÄHDE, SEURAA ja EI TARVETTA eivät muutu.
- **Sade pakkaselle tielle on oma tekstinsä.** Kun tie on nyt kuiva, mutta sen pinta on pakkasella sateen alkaessa, syylaatikossa lukee esimerkiksi: "Vettä sataa pakkaselle tielle noin klo 21. Ensin Sipoonlahti, yhteensä 4 asemaa." Määrä kertoo, monellako asemalla sataa pakkaselle tielle.
- **"Tiellä on vettä, ja pinta painuu pakkaselle"** näkyy vain, kun tie on jo märkä. Jos sade kastelee tien ennen pakkasta, teksti kertoo sen.
- **Nimi ja aika ovat samalta asemalta.** Ennen teksti saattoi sanoa "Ensin Jakomäki", vaikka riski alkoi Sipoonlahdelta.

**Tarkistus (58 yötä 2.11. alkaen ja 30.12. ilta)**
- Öisin (klo 18–08) LÄHDE näkyi 616 ajossa. Aika aikaistui 58 ajossa, tavallisesti tunnin ja enimmillään 8 tuntia.
- Aika siirtyi 24 ajossa enintään tunnin myöhemmäksi. Aiemmin niissä näkyi aika, jossa oli mukana tunnin varoaika. Nyt näkyy riskin alku.
- 16 ajossa kellonajan tilalle tuli "Heti". Niissä ei mitattu liukasta kahden tunnin sisällä.
- Yhtenäkään yönä ei mitattu liukasta ennen näytettyä aikaa. Yöllä 20.–21.11. Brobölentie näytti liukkaalta klo 00.17, mutta lukema oli lainattu Sipoonlahden vialliselta anturilta, joten sitä ei lasketa.
- Vastaus ja kaari tai syylaatikko eivät ole eri mieltä ajasta yhdessäkään ajossa.
- 30.12. illalla: "Ennen klo 21" kaikissa kolmessa paikassa.
- 142 testiä kunnossa.

**Palautus**
- Yksi `git revert` kn1f-yhdistämisestä laskentasäilössä.

## 30.12.2026: Koenäkymän kolme pientä korjausta (kn1e)
Samulin pyyntö. Muutos koskee vain koenäkymää (/kaari/). Nykyinen sivu, varjokomento ja puhelinviestit eivät muutu.

**Mitä muuttui**
- **"Katso klo 22" ei jää voimaan klo 22 jälkeen.** Se on vain kehotus odottaa, ei varoitus. Klo 22 jälkeen vastaus lasketaan heti uudelleen ilman tunnin rauhoitusta. Muuten rauhoitus toimii kuten ennen.
- **Mennyttä katso-aikaa ei näytetä.** Jos sivu on auki, kun katso-aika tulee täyteen, siinä lukee "Päivittyy hetken päästä" seuraavaan päivitykseen asti.
- **Luku ja syy ovat samaa mieltä.** Jos vastaus on EI TARVETTA, mutta tie voi yli 12 tunnin päässä käydä pakkasella, syylaatikko ei enää sano "Tie pysyy plussalla". Siinä lukee esimerkiksi: "Aamuyöllä voi olla pakkasta (alin −0,3° noin klo 06). Ennuste tarkentuu illalla." Vastaus ei muutu.
- **"Heti" vain, kun riski on jo käsillä:** mitattu liukkaus, lumisade alle tunnin päästä tai varjokomennon ensimmäinen riskitunti enintään tunnin päässä. Pelkkä pakkasella oleva asema ei enää riitä. Silloin näkyy esimerkiksi "Ennen klo 23", kuten varjokomennossa.

**Tarkistus (58 yötä 2.11. alkaen)**
- Vastaus vaihtui yössä keskimäärin 1,12 kertaa sekä ennen että jälkeen korjauksen.
- Klo 22 vastaus on viitenä yönä ylempi kuin ennen rauhoitusta (oli 8). 19.12., 24.12. ja 29.12. vastaus on taas EI TARVETTA.
- "Heti" vaihtui kellonaikaan 163 ajossa 2 775:stä. Yhdessä niistä mitattiin liukasta kahden tunnin sisällä: 8.12. klo 15.18 näkymä olisi sanonut "Ennen klo 17", ja liukkaus mitattiin klo 17.18. Lisäksi 15 ajossa "Heti" tulee aiemmin kuin ennen. LÄHDE pysyy kaikissa.
- 128 testiä kunnossa, mukana sivu auki klo 22.00–22.20 ja iltapäivä, jolloin tie on aamuyöllä pakkasella.

**Palautus**
- Yksi `git revert` kn1e-yhdistämisestä laskentasäilössä.

## 30.12.2026: Koenäkymän rauhoitus ja "Tie lähellä nollaa" (kn1d)
Samulin päätös. Muutos koskee vain koenäkymää (/kaari/). Nykyinen sivu, varjokomento ja puhelinviestit eivät muutu.

**Mitä muuttui**
- **Rauhoitus:** vastaus nousee heti, mutta laskee vasta, kun tilanne on ollut tunnin ajan parempi. Odotuksen aikana näkyy edellinen vastaus ja teksti "Tilanne rauhoittumassa". EI TIETOA näkyy aina heti.
- **Tie lähellä nollaa:** kun pilvivaroitus on voimassa ja kylmin mitattu tie on enintään +1 astetta, vastaus on SEURAA, "Tie lähellä nollaa, seuraa nyt". Kun jokin asema menee pakkaselle, teksti on "Tie jo pakkasella".

**Tarkistus (58 yötä 2.11. alkaen, kohdat 1–3 yhdessä)**
- Vastaus vaihtui yössä keskimäärin 1,1 kertaa (alun perin 2,0). Yli kolme vaihtoa oli 3 yönä (alun perin 15).
- "Tie lähellä nollaa" tuli viitenä yönä. Kolmena tie meni pakkaselle 1,0–6,5 tuntia myöhemmin, kahtena se jäi plussalle.
- Klo 22 vastaus on kahdeksana yönä ylempi kuin ennen.

**Palautus**
- Yksi `git revert` kn1d-yhdistämisestä laskentasäilössä.

## 30.12.2026: Koenäkymän korjaukset koeöiden perusteella (kn1c)
Samulin ja Coworkin havainnot kolmesta ensimmäisestä koeyöstä. Muutos koskee vain koenäkymää (/kaari/). Nykyinen sivu, varjokomento, indeksi ja puhelinviestit eivät muutu.

**Vastaus**
- **Pelkkä Digitraffic ei riitä.** Jos vain Digitraffic varoittaa enintään 3 asemalla ja oma malli pitää tien niillä yli +1 asteessa aamuun asti, vastaus on SEURAA: "Digitraffic varoittaa, oma malli ei".
- **Yhden ajon nousu ei riitä.** Pelkkä Digitrafficin varoitus nostaa vastauksen vasta, kun se toistuu kahdessa peräkkäisessä puolen tunnin ajossa. Mitattu liukkaus, pakkasella oleva asema ja muut syyt nostavat heti.
- **LÄHDE-vastauksella on aina syy.** Jos selvää syytä ei löydy, siinä lukee "Ennuste muuttui" ja asemat.
- **Lyhyt katko ei näy.** Jos oman mallin haku epäonnistuu kerran, käytetään edellistä ennustetta, kun se on enintään 75 minuuttia vanha.
- **Vastausloki** vaihtuu uuteen yöhön klo 12, ei klo 18.

**Näkymä**
- Kaaren alla näkyvät aina "Tie alin nyt" ja "Tie alin aamuun asti". Kaaren keskellä lämpö näkyy vain, kun kaarta on vedetty.
- Punainen rivi kertoo, jos tilanne on heikentynyt klo 18 tai 22 jälkeen.
- Kaikki tien lämmöt tulevat mittauksista ja omasta mallista.
- Klo 14–08 kaari päättyy aina klo 8:aan. Yli 12 tunnin päässä olevat tunnit ovat vaaleampia.
- Valitun tunnin luku ei jää pallon alle, vaan sen ympärillä on kehys.
- Kelikartta rajautuu asemien ympärille, ja nollaraja näkyy aina. Samassa kohdassa olevat asemat ovat yksi piste, jossa on lukumäärä. Napautus avaa nimilistan.
- Violetti rengas näyttää kuuran määrän. Täysi rengas on sama raja kuin säännöissä.
- Epävarmuusjana on nyt vinossa, koska piste liikkuu vinosti, kun tie jäähtyy.
- "Miten yö meni": JÄÄTYI vain, kun liukkaus on mitattu. Muuten PAKKASELLA.

**Tarkistus**
- 58 yötä 2.11. alkaen: vastaus vaihtui yön aikana yhteensä 108 kertaa (ennen 115). Klo 18 vastaus muuttui kahtena yönä, 7.11. ja 19.11.: LÄHDE → SEURAA. Kumpanakaan tie ei käynyt pakkasella.
- Ajoissa, joissa vastaus laski LÄHDE-vastauksesta, ei samana yönä mitattu liukkautta. Kun tie myöhemmin meni pakkaselle, LÄHDE oli palannut viimeistään silloin, paitsi 30.12. aamulla, kun varjokomentokin oli "ei".
- Muilta osin vastaus on sama kuin ennen kaikissa 2 768 arkistoajossa.
- Kuura 28.12. klo 4.17: Keimola 2,7, Vantaankoski 2,5, Sipoonlahti 2,1, kuten mitattu.
- 110 testiä: säännöt, kaaren pituus, 390 px ja työpöytä, vaalea ja tumma, veto kosketuksella. Oikealla iPhonella ei ole kokeiltu.

**Ei vielä mukana**
- Vastauksen rauhoitus (60 min) ja "Tie lähellä nollaa" odottavat Samulin päätöstä.

**Palautus**
- Yksi `git revert` kn1c-yhdistämisestä laskentasäilössä.

## 27.12.2026: Koenäkymän kolme korjausta (kn1b)
Coworkin tarkistus ja Samulin päätös. Muutos koskee vain koenäkymää (/kaari/). Nykyinen sivu, varjokomento ja puhelinviestit eivät muutu.

**Mitä muuttui**
- **Pilvivaroitus** voi alkaa vain klo 18–04. Jo alkanut varoitus pysyy klo 8:aan.
- **Mitattu liukkaus** tarkoittaa vain kitkaa alle 0,6. Jää tai lumi anturilla ei yksin riitä.
- **Tie jo pakkasella, mutta varjokomento "ei":** vastaus on EI TARVETTA ja sen alla "Tie pakkasella, liukkausriski pieni". Syylaatikko ei enää sano tällöin, että tie pysyy plussalla.

**Tarkistus**
- Coworkin 8 tarkistusyötä: vastaukset ja kellonajat edelleen samat.
- Mitattu liukkaus: 0 poikkeavaa ajoa varjokomentoon verrattuna (1 598 ajoa).
- Pilvivaroitusyöt: 4.11., 7.11., 8.11., 19.11., 30.11., 4.12., 5.12., 18.12. ja 23.12. Yönä 13.11. pilviehto täyttyi, mutta vastaus oli LÄHDE, joka syrjäyttää varoituksen.
- 54 testiä kunnossa.

**Palautus**
- Yksi `git revert` kn1b-yhdistämisestä laskentasäilössä.

## 27.12.2026: Uuden Tilanne-näkymän koeversio (kn1)
Samulin uudenvuodenkierros, Coworkin pyyntö. Koenäkymä on omassa osoitteessaan https://sambbor.github.io/Vantaakeli/kaari/, eikä sivulta ole sinne linkkiä. Nykyinen sivu, varjokomento, puhelinviestit, aamuvertailu ja Päivystyskirja eivät muutu.

**Mitä näkymä tekee**
- **Vastaus:** LÄHDE, SEURAA, EI TARVETTA tai EI TIETOA. Mukana on hetki, esimerkiksi "Ennen klo 19" tai "Katso klo 02".
- **Hetki** lasketaan omasta tienpintamallista ja sen aiemmista virheistä: noin tunti ennen aikaa, jolloin jollakin asemalla on vähintään 25 %:n mahdollisuus pakkaseen.
- **Pilvivaroitus:** jos pilvi voi rakoilla ja tie on lähellä nollaa, näkymä pyytää katsomaan uudelleen, vaikka ennuste pitää tien plussalla.
- **EI TIETOA:** kun laskenta on yli tunnin vanha tai alle 8 asemalla on tuore mittaus. Selain tarkistaa iän minuutin välein.
- **Syy ja suola** kerrotaan sanoin, ja kelikartta näyttää asemat. Klo 6–12 painike "Miten yö meni" näyttää mitatun yön.
- **Vastausloki:** data/vastaukset, yksi tiedosto yötä kohti.

**Tarkistus**
- Coworkin tarkistusyöt (8 yötä, klo 18 ja 22): kaikki vastaukset ja kellonajat samat. 23.12. pilvivaroitus alkoi klo 22.47 ja LÄHDE klo 02.47.
- Pilvivaroitus tuli kaikkina kahdeksana odotettuna yönä eikä yhtenäkään kielletyistä. Lisäksi se tuli 8.11., 13.11., 14.11., 3.12. ja 6.12.
- Mitattu liukkaus olisi muuttanut vastauksen 15 ajossa 1 598:sta 24.11. alkaen (jää tai lumi anturilla; kitka ei yhdessäkään).
- 47 testiä: säännöt, puuttuva malli, EI TIETOA, sivu auki yön yli, veto puhelimella, vaalea ja tumma, 390 px ja työpöytä. Oikealla iPhonella ei ole kokeiltu.

**Palautus**
- Yksi `git revert` tästä yhdistämisestä. Koenäkymä ja sen laskenta poistuvat, muu jatkuu ennallaan.

## 27.12.2026: Kaksi korjausta keruun laskentaan (ek1)
Codexin katselmus 25.12.2026, Coworkin pyyntö. Kelisivun ulkoasu ja säännöt (v26) ovat ennallaan.

**Mitä muuttui**
- **Ennustekatko:** jos Digitrafficin tieennuste puuttuu, varjokomento ei antanut toimenpidettä, vaikka oma tienpintamalli oli tuore. Nyt oman mallin enintään 12 tunnin ennuste kelpaa, kun se on enintään 75 minuuttia vanha. Tämä muuttaa varjokomentoa ja puhelinviestiä vain ennustekatkossa.
- **Seuraava aamu klo 8:** kesäaikaan siirtymistä edeltävänä iltana (27.3.2027 klo 23 jälkeen) laskenta olisi jatkunut päivän liian pitkälle. Nyt päivä lasketaan kalenterista. Sama virhe korjattiin illan vuorokaudesta (31.10.2027 klo 17–18), suolamerkinnän kellonajasta ja osuvuusnäkymän öistä.

**Tarkistus**
- Arkisto sellaisenaan 2.11.–27.12. (2 628 ajoa): ei yhtään muutosta. Ennuste on puuttunut kaikilta asemilta vain 17.11. klo 11.17 ja 9.12. klo 12.17.
- Samat yöt ilman Digitrafficin ennustetta, klo 18 ja 22: toimenpide-ehdotuksia oli ennusteen kanssa 35. Ilman ennustetta niistä jäi ennen korjausta 0 ja korjauksen jälkeen 29.
- Uusi testi `ek1` (kellonajat, kuun ja vuoden vaihde, katko). Muut testit ennallaan.

**Palautus**
- Yksi `git revert` ek1-yhdistämisestä laskentasäilössä.

## 24.12.2026: Keruu käyttää aina uusinta aineistoa, ja sivu julkaistaan, vaikka tallennus epäonnistuu (rm1)
Huoltopyyntö (Cowork 24.12.2026). **Ei sääntömuutosta:** säännöt, tasot, puhelinviestit, varjokomento ja aamuvertailu ovat ennallaan.

**Miksi**
- Keruuajo #7993 (21.12. klo 2.17 Suomen aikaa) kaatui tallennukseen, eikä sivua julkaistu siitä ajosta.
- **Syy lokista:** ajo luotiin klo 2.17, mutta GitHub aloitti sen vasta klo 2.59. Ajo haki silti säilön klo 2.17 tilanteen. Sillä välin klo 2.47 ajo oli jo tallentanut uudemman aineiston, joten samat rivit olivat ristiriidassa lähes kaikissa päivittyvissä datatiedostoissa (Vantaa, Salo ja Herttoniemi).
- Viive ei tullut omasta jonostamme: kolme myöhemmin käynnistettyä ajoa meni sen ohi. GitHub ei kerro viiveen syytä.
- Sama viive osui kevyeen ajoon #7998. Se ei kaatunut, mutta laski ja julkaisi sivun noin tunnin vanhalla säilön aineistolla.

**Mitä muuttui**
- **Keruu, suolamerkintä ja Päivystyskirja** hakevat aina säilön uusimman tilanteen, vaikka ajo olisi odottanut jonossa.
- **Keruu:** jos tallennus epäonnistuu, sivu julkaistaan silti tämän ajon aineistolla. Ajo merkitään punaiseksi vasta viimeisessä vaiheessa, joten vika näkyy Actionsissa.
- Epäonnistuneen tallennuksen jälkeen tiedostot palautetaan ajon omaan aineistoon, jotta sivulle ei päädy ristiriitamerkintöjä.

**Hyvä tietää**
- Jos tallennus epäonnistuu, ajon rivit puuttuvat säilöstä. Seuraava kevyt ajo laskee sivun viimeksi tallennetulla aineistolla, kunnes täysi keruu onnistuu.
- Punainen ajo ei estä varakeruuta, kuten ennenkin.

**Tarkistus**
- Tallennusvaihe ajettiin paikallisesti 21.12. oikealla aineistolla neljässä tapauksessa:
  - vanha tilanne kuten ajossa #7993: sama ristiriita, tallennus epäonnistuu, julkaisupaketti on ehjä ja sisältää ajon aineiston;
  - uusin tilanne: tallennus onnistuu;
  - GitHub ei ota tallennusta vastaan: julkaisupaketti on ehjä;
  - Päivystyskirja tallentaa samaan aikaan: molemmat tallentuvat.
- Työnkulkutiedostojen rakenne on tarkistettu. Punaiseksi merkitsevää vaihetta ei voi ajaa ennen yhdistämistä.

**Palautus**
- Yksi `git revert` rm1-yhdistämisestä tässä säilössä.

## 22.12.2026: Nopeampi keruu ja neljä vikakorjausta (nk1)
Samulin pyyntö 22.12.2026 (koodin läpikäynti, "Tee kaikki korjaukset"). **Ei sääntömuutosta:** säännöt (v26), tasot, puhelinviestit, varjokomento ja aamuvertailu ovat ennallaan.

**Nopeutukset**
- **Tallennus:** keruu, suolamerkintä ja Päivystyskirja hakivat ennen tallennusta kaikki säilön haarat historioineen. Nyt haetaan vain päähaara. Täysissä keruuajoissa tallennusvaihe kesti 58–83 s; mitattuna pelkkä haku lyheni 65 sekunnista alle sekuntiin.
- **Laskenta:** Suomen ajan päivä ja tunti lasketaan kerran tunnissa eikä joka riville. Oppiminen ja tuloskortti: 13,6 s → 1,0 s, tulos täsmälleen sama.

**Korjaukset**
- **Toimenpidekartat (koko Suomi ja Heinola):** Digitraffic säilyttää ajot enää noin vuorokauden, mutta päivän sai valita 60 (Heinola 30) päivän takaa ja kartta väitti, ettei kirjauksia ole. Nyt valinta ulottuu eiliseen, ja vanhemmasta jaksosta kerrotaan, ettei toteumia enää saa.
- **Asemalista:** jos yhden aseman tietojen haku epäonnistui listan viikkouusinnassa, asema puuttui keruusta 7 vuorokautta. Nyt käytetään vanhaa tietoa ja yritetään uudelleen seuraavassa ajossa.
- **Tiesää-arkisto:** Ilmatieteen laitoksen katkossa haku toistui tuhansia kertoja, ja ajo katkesi ennen tallennusta. Nyt haku jätetään seuraavaan ajoon, ja asemamittaukset tallentuvat.
- **Testit:** `tm` ja `suola` ajetaan nyt automaattisesti. Uusi testi `asemalista` (9 tarkistusta).

**Tarkistus**
- Kaikki yksikkötestit ok (säännöt: 1 512 tapausta ennallaan), 34 näkymää ok, kartat selaimessa ilman virheitä, katkot simuloitu.

**Palautus**
- `git revert` nk1-yhdistämisestä säilössä, jonka muutos halutaan perua. Säilöt eivät riipu toisistaan.

## 21.12.2026: Asemat ilman tieennustetta (te1)
Samulin pyyntö 21.12.2026. **Vantaalla muuttuu vain näkymä:** taso, puhelinviestit, varjokomento ja aamuvertailu ovat ennallaan. Salon indeksin muutos on Samulin hyväksymä.

**Mitä havaittiin**
- Vantaan asema Sipoo Brobölentie (1117, tie 148) ja Salon asemat Perniö (2018, tie 52), Korvenpää, Kettulanmäki, Kolmperä ja Aneriojärvi (tie 110) näyttivät sivulla "ei tieennustetta lähellä". Liukkausruudukko oli raidoitettu koko vuorokauden.
- **Ennustekohtia on:** Digitrafficilla on jokaisen aseman kohdalla oman tien ennustekohta 0–9 metrin päässä, ja kaikilla on ennuste.
- **Syy:** sivu otti tarkat tiekohdat vain teiltä, joilla urakalla on myös reittiosuus. Salossa reittiosuus on vain valtatiellä 1, joten teiden 52 ja 110 kohdat pudotettiin pois. Vantaalla tie 148 ei ole urakan reittiosuuksissa.
- Keruu (varjokomento ja puhelin) ei rajaa tienumeron mukaan. Se on käyttänyt näitä ennustekohtia koko ajan.

**Mitä muuttui**
- **Salo:** sivu käyttää nyt jokaisen aseman omaa lähintä ennustekohtaa (enintään 3 km), samalla säännöllä kuin keruu.
  - Perniö, Korvenpää, Kettulanmäki, Kolmperä ja Aneriojärvi saavat Digitrafficin tieennusteen.
  - Tupuri (2004) ja Valkjärvi (2065) käyttävät oman tiensä 110 kohtaa moottoritien kohdan sijaan.
  - Sivun Salon indeksi vastaa nyt keruun varjokomentoa.
- **Vantaa 1117:** sivu ei vielä ota tiekohtaa 148.4 käyttöön, koska se voisi muuttaa Vantaan tasoa (ks. alla).
  - Oman tienpintamallin tunnit näytetään nyt kuten muilla asemilla: ruudukossa ei raidoitusta, meteogrammissa ja taulukossa ei ≈-merkintää.
  - Ehto on sama kuin Tilanteessa: arviota ovat vain tunnit, joilla ei ole Digitrafficin ennustetta eikä oman mallin tuntiennustetta, sekä oman mallin yöversion tunnit.
  - Meteogrammissa lukee "tieennuste: oma tienpintamalli". Indeksi käyttää jo ennestään oman mallin tienpintaa 12 tunnin ajan.
- **Kelaus:** tilarivillä lukee nyt "toteumia ei enää saatavilla (Digitraffic säilyttää noin 1 vrk)". 21.12. mitattuna 26 tuntia vanhat ajot vielä löytyivät, 30 tuntia vanhat eivät.

**Vaikutus**
- **Vantaa:** sivun laskenta ajettiin ennen ja jälkeen samalla aineistolla. Kaikkien 12 aseman indeksi ja ext-tieto olivat tunti tunnilta samat, ja taso oli sama. Säännöt v26: kaikki 1 512 tapausta ennallaan.
- **Salo:** 21.12. illalla indeksit olivat samat, koska keli oli lämmin. Keruun varjokomennoissa (122 ilta- ja yöpäätöstä 21.10.–20.12.) nämä seitsemän asemaa nostivat Salon tasoa yksin 18 kertaa. Sivun Salon taso on siis jatkossa näinä öinä todennäköisesti korkeampi kuin ennen, samalla tasolla kuin varjokomento.

**Avoin päätös Samulille**
- Vantaan 1117 voisi käyttää Digitrafficin tiekohtaa 148.4 kuten keruu jo tekee. Varjokomennoissa 1117 nosti Vantaan tasoa yksin kuudesti: 17.10., 20.10., 19.11., 3.12., 16.12. ja 19.12. Siksi sitä ei tehty tässä.

**Tarkistus**
- Uusi testi `testit/tieennuste.test.mjs` (10 tarkistusta).
- Säännöt, tilanne, ilmoitus, totuus, aamukysely ja työt ok. Kaikki 34 näkymää ok.
- Selaimessa: 1117 raidoitettu 12/24 tuntia (ennen 24/24). Perniö ja Kettulanmäki 12/24 tuntia ja tieennuste näkyy. Ei sivuvirheitä.

**Palautus**
- Yksi `git revert` Vantaakeli-laskennan te1-yhdistämisestä. Seuraava keruuajo julkaisee edellisen sivun.

## 21.12.2026: Liukkausennusteen selkeytys ja meteogrammin viimeistely (ks6)
Samulin pyyntö ja hyväksyntä 21.12.2026 (Antigravity). **Ei sääntömuutosta:** liukkaussäännöt (v26), päätöslaatikon tasot, keruu, puhelinviestit, totuus, aamuvertailu ja Päivystyskirja ovat täysin ennallaan.

**Mitä muuttui**
- **Liukkausennuste-ruudukko selkeämmäksi:**
  - Ruudukkoon lisättiin selkeä pystyraja päivystysikkunan loppuun (`klo 08 asti` tai `10 h`) sekä hienovarainen vuorokauden vaihtumisen merkki keskiyölle (`00`).
  - Aseman nimeä ruudukossa tai `Ensimmäiset riskit` -listan riviä klikkaamalla pääsee nyt suoraan kyseisen aseman meteogrammiin.
  - Otsikon turha kehitysvaiheteksti tiivistettiin pois (tarkemmat selitteet pysyvät `?`-painikkeen takana).
- **Meteogrammin viimeistely koneelle ja puhelimeen:**
  - Kuvaajan alapuolella ollut 13 kohdan seliteblokki laitettiin oletuksena kiinni `Selite`-palkin taakse (kuten Tilannekartassa), jolloin `Tiesääasemat nyt` nousee heti näkyviin.
  - Puhelimessa kuvaajan napautus lukitsee nyt tunnin lukemat ja tienpintakäyrän pisteen näkyviin myös sormen noston jälkeen (`× Nyt` palauttaa nykyhetkeen), ja pitkä painallus + liu'utus skannaa tunnit sulavasti ilman sivun karkaamista alta.
  - Tietokoneella `←` ja `→` -nuolinäppäimet vaihtavat asemaa suoraan meteogrammissa.

**Tarkistus ja palautus**
- Kaikki yksikkötestit, julkaisutarkistus ja 34 näkymän selaintesti (Vantaa, Salo, Herttoniemi × tietokone ja puhelin) menivät läpi ilman virheitä.
- Muutos yhdistetään yhtenä commitina `Vantaakeli-laskenta`-säilöön ja voidaan perua kokonaan yhdellä `git revert`-komennolla.

## 21.12.2026: Tilannekartan peruskorjaus, laaja sadealue ja talvitutka (ks5)
Samulin pyyntö ja hyväksyntä 21.12.2026 (Antigravity). **Ei sääntömuutosta:** liukkaussäännöt (v26), päätöslaatikon tasot, keruu, puhelinviestit, totuus, aamuvertailu, Päivystyskirja ja Jälkiselvityksen kartta ovat täysin ennallaan.

**Miksi**
- Tietokoneella Tilannekartta leikkasi lähes puolet urakan korkeudesta pois (esim. Kerava ylhäältä ja eteläosat alhaalta), eikä karttaa voinut raahata tai zoomata rullalla oletusnäkymässä.
- Vanha tutka näkyi vain kapealla urakka-alueella ilman taustakarttaa ja käytti kesäkynnystä, jolloin lähestyvät talvisaderintamat näkyivät liian myöhään ja heikko pakkaslumi katosi.

**Mitä muuttui**
- **Koko urakka aina näkyviin ja toimiva ohjaus koneella:** kartta sovittaa nyt koko urakka-alueen kaikkine asemineen kerralla ruutuun (Vantaa, Salo ja Herttoniemi). Hiiriraahaus toimii heti, rullazoom toimii karttaa klikattua tai `Ctrl+rulla`-yhdistelmällä (Esc vapauttaa vierityksen), `↺` palauttaa koko näkymän ja `⤢` avaa aidon koko ruudun tilan.
- **Yksi painallus `Urakka | Sadealue`:** oletuksena aukeaa `Urakka`, ja `Sadealue` avaa laajan Etelä-Suomen sadenäkymän (~450×280 km: Turku–Tampere–Lahti–Kotka–Tallinna, Salolla Ahvenanmaalle saakka), josta lähestyvät saderintamat näkyvät 2–4 tuntia etukäteen. Urakka erottuu korostuskehyksellä ja klikattavalla koontimerkillä (`Vantaa −2,3°`).
- **Upotettu kevyt taustakartta:** Etelä-Suomen, Ahvenanmaan ja Viron rannikko, päätiet ja ympäröivät kaupungit piirtyvät suoraan sivulta ilman ulkoisia karttapalveluita tai API-avaimia ja toimivat myös tummassa tilassa. Herttoniemen tarkka Helsingin taustakartta säilyy `Urakka`-tilassa.
- **FMI:n talvitutka (`−20 dBZ`) ja `2 h` animaatio:** tutka käyttää talvista herkkää yhdistelmätasoa, joka näyttää myös kevyen kuivan pakkaslumen (Salolla sadetyypissä Korppoon tutka). Animaatio kattaa nyt 2 tuntia (10 min välein, edelleen vain 13 kuvaa).
- **Siistimpi 1+1-rivinen ohjauspalkki:** turha yksivalintainen `Tiet`-valikko poistettiin, `▶ Toista 2 h` -soitin siirrettiin kiinteäksi riviksi kartan alle ja `Selite` on oletuksena kiinni.
- **Aseman esikatselukortti kartalla:** aseman klikkaus näyttää pienen tiivistelmäkortin (tie, ilma, kastepiste, keli, kitka, 12 h indeksi + `Avaa meteogrammi →` ja lähikamera) heittämättä käyttäjää vahingossa pois kartalta.

**Tarkistus ja palautus**
- Kaikki yksikkötestit, julkaisutarkistus ja 34 näkymän selaintesti (Vantaa, Salo, Herttoniemi × tietokone ja puhelin) menivät läpi ilman virheitä.
- Muutos yhdistetään yhtenä commitina `Vantaakeli-laskenta`-säilöön ja voidaan perua kokonaan yhdellä `git revert`-komennolla.

## 21.12.2026: Ulkoasun ja karttojen siivous (ks4)
Samulin hyväksymät visuaaliset parannukset 21.12.2026 (Antigravity). **Ei sääntömuutosta:** liukkaussäännöt (v26), päätöslaatikon tasot, keruu, puhelinviestit, totuus, aamuvertailu ja Päivystyskirja ovat täysin ennallaan.

**Mitä muuttui**
- **Tiiviimpi yläpalkki:** yläotsikon turha alaseliteteksti poistettiin, ja kun kaikki tietolähteet ovat kunnossa, lähdepalkki tiivistyy yhdeksi pieneksi merkiksi yläpalkkiin (`12/12 lähteet ok`, puhelimessa `12/12`). Napauttamalla merkkiä koko lähdelista aukeaa edelleen, ja vian tai varoituksen sattuessa lähdepalkki tulee heti näkyviin normaalisti. Puhelimessa yläpalkki mahtuu nyt aina kahdelle riville.
- **Selkeämpi Tilanne-välilehti:**
  - `Kelikatsaus`-tekstilaatikko poistettiin.
  - Päällekkäinen `Toimenpidetarve · Seuraavat 10 h` -otsikko piilotetaan silloin, kun päätöslaatikko näkyy yläreunassa.
  - `Kriittisimmät asemat nyt` -laatikot asettuvat tietokoneella tasaiseen 3×2-ruudukkoon ilman yksittäistä orpokorttia toisella rivillä.
- **Tiesääasemat-välilehden pienet korjaukset:**
  - Asemien valinta ja meteogrammi pidettiin ennallaan.
  - Korttinäkymää koskeva ohjeteksti (`Reunaväri ja luku = …`) piiloutuu, kun `Taulukko`-näkymä on valittuna.
  - Asemakorttien minikäyrien yläreunaan lisättiin tilaa, jotta `+12 h` -merkintä ei mene nousevan ennustekäyrän päälle.
- **Kelikamerat puhelimessa:** kaikki kamerakuvakulmat näkyvät edelleen kerralla, mutta suodatinpalkki tiivistyi puhelimessa kahdelle riville (`Tie` ja `Järjestys` rinnakkain).
- **Tilannekartta, Jälkiselvitys ja Liukkausennuste:**
  - Tilannekartan enimmäiskorkeus tietokoneella sovitettiin paremmin ruudulle, jotta kartta, zoom-painikkeet ja seliterivi mahtuvat kerralla näkyviin.
  - Jälkiselvityksen kartan päällekkäiset asemaympyrät korvattiin pyöristetyillä lämpötilatageilla, jotka väistävät toisiaan ja paikannimiä (sama tyyli kuin Tilannekartassa).
  - Liukkausennusteen kalibrointiselite siirrettiin osion `?`-painikkeen taakse muiden selitteiden joukkoon.

**Tarkistus ja palautus**
- Kaikki yksikkötestit, julkaisutarkistus ja 34 näkymän selaintesti (Vantaa, Salo, Herttoniemi × tietokone ja puhelin) menivät läpi ilman virheitä.
- Muutos on toteutettu yhdellä commitilla `Vantaakeli-laskenta`-säilössä ja voidaan perua kokonaan yhdellä `git revert`-komennolla.

## 21.12.2026: Yön kelauksen työt talteen (kl1)
Samulin pyyntö 21.12.2026. **Ei sääntömuutosta:** säännöt (v26), tasot, puhelinviestit, totuus ja aamuvertailu ovat ennallaan.

**Miksi**
- Digitraffic säilyttää suolaus-, auraus- ja hiekoitusajot enää noin vuorokauden. 21.12. mitattuna 26 tuntia vanhoja ajoja vielä löytyi, 30 tuntia vanhoja ei enää.
- Siksi kelaus näytti vanhoille öille "0 ajoa", vaikka ajoja oli. Esimerkiksi lumiyö 17.12. näytti tyhjältä.

**Mitä muuttui**
- **Keruu tallentaa urakan omat ajot** jokaisella täydellä ajolla tiedostoon `data/tyot/VVVV-KK-PP.json`. Mukana ovat suolaus, auraus ja hiekoitus viivoineen.
  - Vuorokausi on klo 8–8 Suomen aikaa.
  - Rajaus on sama kuin Päivystyskirjan yöpaketissa (`kirja/verkko.json`), joten kelaus ja Päivystyskirja näyttävät samat ajot.
  - Sama kirjaus ei tallennu kahdesti, koska tunniste estää tuplat.
  - Viivat harvennetaan noin 20 metrin tarkkuuteen ja koordinaatit pyöristetään viiteen desimaaliin.
  - Jos tallennus epäonnistuu, keruu jatkaa normaalisti.
- **Kelaus lukee valmiin vuorokauden ajot tiedostosta.** Digitrafficista haetaan enää kesken olevalle vuorokaudelle ja silloin, kun tiedostoa ei ole.
  - Ensimmäinen tallennuspäivä on vajaa. Silloin kelaus kokeilee ensin Digitrafficia. Jos sieltä ei enää löydy mitään, kelaus käyttää tiedostoa ja kertoo, mistä kellonajasta alkaen ajot ovat mukana.
- **Kun ajoja ei enää saa mistään,** tilarivillä lukee "toteumia ei enää saatavilla (Digitraffic säilyttää noin 2 vrk)" eikä "0 ajoa". Raja on puolitoista vuorokautta.
- **Ennen tallennusta olleet yöt:** jos Päivystyskirjan yöpaketissa on ajoviivat, kelaus näyttää ne. Tällaisia öitä ovat 3.11., 29.11., 30.11., 12.12. ja 17.12. Yöpaketin ajot kattavat klo 16–08, ja niiden viivat on harvennettu.
- **Päivystyskirjan yöpaketin uudelleenajo ei enää hae vanhan yön ajoja Digitrafficista.** Tämä koskee käsin ajoa, kun yön päättymisestä on yli 12 tuntia.
  - Ajot otetaan ensin keruun tallentamasta tiedostosta. Jos sitä ei ole, käytetään aiemman paketin ajoja. Paketin huomautus kertoo, kumpaa käytettiin.
  - Aiemmin uudelleenajo olisi saanut Digitrafficista tyhjän vastauksen ja pyyhkinyt yön ajot sekä Vantaan rivin koko Suomen koosteesta.
  - Aamun ajastettu paketti toimii kuten ennenkin, koska se tehdään heti yön päätyttyä.
- **Tiesää-arkisto, Heinolan talvihoitoreitit:** viikoittainen 60 vuorokauden haku ei enää korvaa aiempia reittejä, jos Digitraffic antaa alle puolet jaksosta. Testissä haku palautti vain 1,1 vuorokautta. Seuraava ajo olisi ollut maanantaina 21.12. ja olisi korvannut reitit lähes tyhjällä aineistolla.

**Ehtivätkö tulokset muuttua?**
- Eivät. Käytiin läpi kaikki myöhemmin tehdyt yöpaketit:
  - 3.–4.11. tehtiin uudelleen 6.11.
  - 10.–12.12. tehtiin uudelleen 14.12.
  - 12.–26.11. käsiteltiin 28.11.
- Yhdessäkään ajot eivät vähentyneet. Digitraffic säilytti ajot silloin vielä yli 3 vuorokautta, ja 14.12. uudelleenajo jopa lisäsi ajoja: 10.12. 3 → 7, 11.12. 2 → 4 ja 12.12. 0 → 38.
- Muut jälkiajot eivät hae ajoja Digitrafficista:
  - ak1b:n jälkiajo lukee `data/komennot`- ja `data/nights`-tiedostoja.
  - Aamuvertailu käyttää keruun omaa 24 tunnin hakua heti yön jälkeen.
  - Keruun jälkitäydennykset eivät hae ajoja uudelleen.
  - Retro ja koko Suomen kooste käyttävät Tiesää-arkiston omaa toteumakeruuta, joka hakee aina vain viimeisimmän vuorokauden.
- Heinolan ja koko Suomen karttasivut hakevat vain viime tunteja, joten niitä tämä ei koske.

**Tiedoston koko**
- Harvennettuna yksi ajokirjaus vie noin 180 tavua. Arvio perustuu 2 498 todelliseen kirjaukseen, joissa oli keskimäärin 3,6 pistettä.
- Lumiyö 17.12. olisi ollut noin 20 kilotavua: yöpaketissa oli 105 omaa kirjausta. Yläraja on noin 400 kilotavua, jos kaikki keruun laskemat noin 2 200 kirjausta olisivat omia.
- Hiljainen vuorokausi vie alle kilotavun.

**Tarkistus**
- Uusi testi `testit/tyot.test.mjs`: 22 tarkistusta ok.
  - Mukana ovat rajaus, ketjut ja naapurin kone, harvennus, vuorokausiraja, tuplat, tyhjä vuorokausi ja vajaa ensimmäinen päivä.
  - Rajaus antoi 152 kirjauksen koeaineistolla täsmälleen samat ajot kuin yöpaketin oma koodi (92/92).
- Muut testit: säännöt v26 (kaikki 1 512 tapausta ennallaan), tilanne, ilmoitus, totuus ja aamukysely ok. Kaikki 34 näkymää ok.
- Selaintesti kattoi seuraavat tapaukset, eikä sivulla ollut virheitä:
  - kelaus tiedostosta;
  - tyhjä vuorokausi;
  - vajaa ensimmäinen päivä, sekä Digitrafficin kanssa että ilman;
  - yöpaketin viivat 29.11.;
  - 10.12. "ei enää saatavilla";
  - kesken oleva vuorokausi.
- Lumiyö 17.12. tehtiin uudelleen kahdesti:
  - aiemmasta paketista: 105 ajoa ja samat 440 solua, Vantaan rivi ennallaan;
  - tallennetusta tiedostosta: 105 ajoa, 437/440 solua, Vantaan rivi ennallaan.
- Keruu ajettiin kokeeksi datakopiolle: paluuarvo 0, ja vuorokausitiedostot syntyivät.

**Palautus**
- Tallennus pois: `KL_KAYTOSSA = false` tiedostossa `Vantaakeli-laskenta/collector/collect.mjs`. Kelaus käyttää silloin olemassa olevia tiedostoja ja muuten Digitrafficia kuten ennen.
- Kokonaan pois: `git revert` Vantaakeli-laskennan kl1-yhdistämisestä ja tämän säilön kl1-yhdistämisestä. Revert poistaa myös `kirja`-kansion keruun `sparse-checkout`-listasta. `data/tyot`-kansion voi jättää tai poistaa.
- Heinolan reittien suojaus: `git revert` Tiesää-arkiston kl1-muutoksesta (reitit.py).

## 21.12.2026: Ennusteet luvuin piiloon ja tiivis 7-sarakkeinen asemataulukko (ks3)
Samulin päätös 21.12.2026 ("vähemmän on enemmän" -periaate; toteutus Antigravity, tiedote Claudelle `Vantaakeli-laskenta/claude/handoff-2026-12-21-ks3.md`). **Ei sääntö-, taso- eikä keruumuutosta:** säännöt (v26), päätöslaatikon taso, keruu, puhelinviestit, totuus ja aamuvertailu ovat täysin ennallaan.

**Mitä muuttui**
- **Ennusteet luvuin (24 h) piiloon:** Meteogrammin alla ollut 24 rivin numerotaulukko on nyt oletuksena kiinni yhtenä siistinä palkkina (`Ennusteet luvuin (24 h) · Avaa taulukko ▸`), joten `Tiesääasemat nyt` nousee heti meteogrammin alle. Koko laskenta (17 saraketta) aukeaa edelleen yhdellä klikkauksella (ja automaattisesti Liukkausennusteen linkistä).
- **Tiesääasemat nyt -taulukon tiivistys ja elävöitys:** 16 saraketta tiivistetty **7 selkeään sarakkeeseen** (ilman 24 h -käyrää): Asema (tienumeromerkillä ja mittausajalla), 12 h Indeksi, värikoodattu Tie °C + suuntanuoli, Ilma / Kastep. + erotus, Keli & kitka (varoitus vain kun päällä, ei 12× vihreää OK-merkkiä), Kuura / Sade (nollat vaimennettu) sekä Tuuli · Näkyvyys (sumu `< 1 km` korostettuna).
- **Järjestys ja klikkaus:** Taulukko tottelee nyt `Riski ensin / Tiejärjestys` -kytkintä ja koko aseman rivi avaa meteogrammin.

**Peruutus**
- Yksi `git revert` `Vantaakeli-laskenta`-säilössä; seuraava 10 min keruuajo palauttaa edellisen sivun automaattisesti.

## 20.12.2026: Kelisivun rauhoitus, kartan lämpötilatagit ja puhelimen selaus (ks2)
Samulin päätös 20.12.2026 ("vähemmän on enemmän" -periaate; toteutus Antigravity, tiedote Claudelle `Vantaakeli-laskenta/claude/handoff-2026-12-20-ks2.md`). **Ei sääntö-, taso- eikä keruumuutosta:** säännöt (v26), päätöslaatikon taso, keruu, puhelinviestit, totuus ja aamuvertailu ovat täysin ennallaan.

**Mitä muuttui**
- **Asemalistan suuntanuoli:** Tienpinnan lämpötilan muutossuunta (`↘ −0,8°/h`, `→`, `↗`) näkyy nyt selkeästi asemakorteissa, taulukon Suunta-sarakkeessa ja Tilanne-sivun kriittisimmissä asemissa (ei uusia minikäyriä).
- **Tilannekartan lämpötilatagit ja Harja-häivytys:** Asemat näkyvät kartalla selkeinä pyöristettyinä lämpötilatageina (`−1,4°`, `+0,3°`) ilman päällekkäisyyksiä, ja toteutuneet Harja-ajot haalistuvat iän mukaan (alle 2 h kirkas ja vahva, 2–6 h+ asteittain haaleampi).
- **Tilanne-sivun 3-portainen rytmi:** Päätöslaatikko + yläfaktat erottuvat selkeänä ykköstasona ja aikajana + toimenpiteet kakkostasona; **Varjokomento** ja **Viime yö** ovat oletuksena siististi taiteltuina yhden rivin taustapalkkeina ja aukeavat yhdellä napautuksella.
- **Puhelimen yhden käden käyttö:** Alareunan välilehtipalkkia on selkeytetty, ja meteogrammissa pikkupillerilista on korvattu mobiilissa täysleveällä `‹` / alasvetovalikko / `›` -selausrivillä (44×44 px napit + aseman valikko kylmimmästä/riskialtteimmasta alkaen).

**Peruutus**
- Yksi `git revert` `Vantaakeli-laskenta`-säilössä; seuraava 10 min keruuajo palauttaa edellisen sivun automaattisesti.

## 20.12.2026: Kelisivun visuaalisuus, mobiili, jättimeteogrammi ja nopeutus (ks1)
Samulin päätös 20.12.2026 (moniagenttityöpajan pohjalta; toteutus Antigravity, tiedote Claudelle `Vantaakeli-laskenta/claude/handoff-2026-12-20-ks1.md`). **Ei sääntömuutosta:** säännöt (v26), liukkausindeksi, päätöskynnykset, puhelinhälytykset ja aamuvertailu ovat täysin ennallaan.

**Mitä muuttui**
- **Tiesääaseman meteogrammi isommaksi ja tarkemmaksi:** täysleveä työpöydällä (1520 px ruudulla n. 1394 px), korkeampi piirtoalue + **Laajenna**-painike, 1-rivinen pikavalintapalkki kaikille asemille yläpuolella, aikaikkunan valinta (`−6…+18 h` / `−12…+24 h` / `−24…+48 h`), selkeä `0 °C`-jäätymisraja ja pakkasvyöhyke, selitteet pois värikaistaleen päältä, Harja-työmerkit (`S`/`A`/`H`) menneisyyskaistalle, kiinteä lukupalkki (mukana MET Norjan lämpötilahajonta ja sadetodennäköisyys) sekä puhelimessa vieritettävä tarkkuuskanvas ja `Asemat nyt | Meteogrammi` -valitsin.
- **Tilanne-välilehti:** kaikki 4 yläfaktaa klikattavia (hyppy aseman meteogrammiin, liukkausennusteeseen tai karttaan), `Tie alin klo 08 asti` näyttää myös oman mallin yöennusteen (`≈`), yhdistelmäaikajana (`Seuraavat 12 h | Yö 18–08`) alimmalla tienpinnalla (°C), sateella ja `▲`/`◆`-merkeillä, **Kriittisimmät asemat nyt** -pikahyppylista, pääteiden tilapillerit + selkeä `Merkitse suola` -nappi, `✓ Ennuste ennallaan` -pilleri kun ennuste ei muuttunut klo 18/22 jälkeen, puhelinhälytyksen tilapilleri, yölläkin ajantasainen Varjokomento (`K.now`), puhelimessa `Miksi?` oletuksena kiinni sekä korttien kamerakuvat aukeavat Lightboxiin.
- **Päivä-/yötila, Liukkaus, Kamerat ja Kartta:** manuaalinen `Yötila / Päivä` -kytkin yläriviin, korjattu tumman tilan kontrasti, puhelimen liukkausmatriisissa vieritettävät 34×34 px ruudut numeroineen, 2-sarakkeinen kameraruudukko riski-/kylmyysjärjestyksellä ja Lightboxin `← Edellinen / Seuraava →` -selaus, kartan alakulman zoom-napit sekä lähekkäisten asemien (esim. Suutarila) erottelu.
- **Pinnan alta:** MET Norjan ennuste haetaan keruussa ennen liukkausindeksin laskentaa (poistaa 60 min viiveen tasatunnilla), yön tiedostot haetaan rinnakkain, turhat haut ja kuollut koodi poistettu, aikakatkaisujumit estetty, julkinen tilannekuva avautuu heti ilman "Pohdinta puuttuu" -välähdystä ja yläreuna näyttää tuoreuden sekä mahdollisen verkkokatkon.

**Peruutus**
- Yksi `git revert` `Vantaakeli-laskenta`-säilössä (PR #89); seuraava 10 min keruuajo palauttaa edellisen sivun automaattisesti.

## 20.12.2026: Aamukysely – lyhyt auraus ei enää estä kyselyä (ak1b)
Samulin päätös 20.12.2026. Ei sääntömuutosta. Muu aamukysely (ak1) on ennallaan.

**Miksi**
- ak1:ssä mikä tahansa auraus esti kyselyn. Siksi kysely jäi lähtemättä 3.11. (auraus 8 min) ja 17.12. (auraus 40 min), vaikka molemmat olivat toimenpideöitä.

**Mitä muuttui**
- Kysely jää pois vain, jos Harjassa oli yöllä klo 18–08 aurausta urakan teillä **yhteensä vähintään 100 minuuttia**.
- Minuutit lasketaan Harjan noin minuutin mittaisista aurauskirjauksista, kaikki koneet yhteensä.
- Lyhyt auraus ei siis estä kyselyä. Kysely lähtee silti vain, jos sille on muu syy: varjokomento klo 18 tai 22 oli toimenpide, puhelimeen lähti liukkausviesti tai Harjassa oli suolausta tai hiekoitusta.

**Jälkiajo 3.11.–19.12.**
- Lumettomina öinä 3.11.–18.12. kysely olisi lähtenyt **27 / 39** yönä. ak1:llä luku oli 25.
- Uusina mukana 3.11. ja 17.12.
- Lisäksi lumijakson viimeinen yö 16.12. (auraus 96 min, hiekoitusta) jää juuri rajan alle, joten siitäkin kysyttäisiin.
- Myös 19.12. näkyy nyt kyselyöksi, koska yön suolaus on tullut aineistoon ak1:n jälkiajon jälkeen. Tämä ei johdu aurausrajasta.
- Koko jaksolla 3.11.–19.12. kysely olisi lähtenyt 29 / 47 yönä.

**Tarkistus**
- aamukysely.test: 38 tarkistusta, kaikki ok. Uusina mukana raja 100 min (ei kysytä), 99 min ja 8 min (kysytään) sekä pelkkä lyhyt auraus ilman muuta syytä (ei kysytä).
- Muut testit ennallaan.
- Aamuajon kehote ei muutu.

**Palautus**
- Aseta keruussa `AK_AURAUS_MIN = 1` (collect.mjs), niin mikä tahansa auraus estää kyselyn kuten ak1:ssä.
- Tai palauta tämä muutos (PR) kokonaan.

## 20.12.2026: Aamukysely puhelimeen – tarvittiinko yöllä toimenpidettä? (ak1)
Samulin päätös 20.12.2026. Ei sääntömuutosta: totuus, aamuvertailu, kelisivu, sivun päätös (sivupaatos) ja sääntöversio ennallaan. Koskee vain Vantaata, ei Saloa eikä Herttoniemeä.

**Miksi**
- Samuli ei kuittaa jokaista yötä Päivystyskirjassa, joten tieto siitä, tarvittiinko yöllä toimenpidettä, puuttuu monelta yöltä.
- Yön päivystäjä voi vastata aamulla puhelimessa yhdellä napautuksella.

**Mitä muuttui**
- **Kysely puhelimeen kerran yössä:**
  - Kysely lähtee ensimmäisessä keruuajossa, kun aamuvertailu on tehty ja kello on vähintään 08.00.
  - Jos lähetys epäonnistuu, sitä yritetään uudelleen klo 12 asti.
- **Kysely lähtee vain, jos yöllä (klo 18–08) jokin näistä toteutui:**
  - varjokomento klo 18 tai 22 oli toimenpidetasolla;
  - puhelimeen lähti toimenpide- tai "Asema mittaa liukasta" -viesti;
  - Harjassa oli suolausta tai hiekoitusta urakan teillä.
- **Kysely ei lähde, jos Harjassa oli yöllä aurausta** (lumiyö).
- **Viesti:**
  - Kysely lähtee samaan aiheeseen kuin muut viestit, matalalla prioriteetilla (2). Se ei kuluta päivän viestikiintiötä.
  - Otsikko on esimerkiksi "Yö 19.→20.12.: tarvittiinko toimenpide?".
  - Tekstissä on kolme riviä:
    - varjokomento klo 18 ja 22 (esim. "Klo 18 ennakkosuolaus (kuura) · klo 22 seuranta");
    - suolauksen alku Harjasta tai "Ei suolausta";
    - "Olosuhde toteutui 2/12 asemalla".
  - Napautus avaa kelisivun Jälkiselvityksen.
- **Kolme nappia:** Tarvittiin, Paikoin ja Ei tarvittu.
  - Nappi lähettää vastauksen erilliseen vastausaiheeseen (salaisuus NTFY_VASTAUS), jota ei tilata puhelimiin.
  - Ilman salaisuutta kyselyä ei lähetetä eikä vastauksia lueta.
- **Vastausten luku:**
  - Jokainen keruuajo hakee vastausaiheen viestit viimeiseltä 12 tunnilta.
  - Hyväksytyt vastaukset tallentuvat aikaleimoineen tiedostoon data/kirja/vastaukset.json. Yön vastaus on viimeisin.
  - Vain muoto "yö vastaus" hyväksytään, ja yö saa olla enintään 3 vrk vanha. Muut viestit ohitetaan.
  - Lukuvirhe kirjataan lokiin, eikä se pysäytä keruuta.
- **Vastauksen kulku:**
  - Puhelinvastaus tulee aamuvertailun totuuteen tarve-tiedoksi (lähde "puhelin") niinä öinä, joiden kuittauksessa ei ole Samulin tarve-vastausta.
  - Samulin vastaus voittaa aina.
  - "Paikoin" on uusi arvo kyllä / ei / en osaa sanoa -arvojen rinnalla. Se ei muuta totuutta. Tammikuun kierros päättää, miten se lasketaan.
- **Päivystyskirja:**
  - Yön kortissa on rivi "Päivystäjä (puhelin): tarvittiin / paikoin / ei tarvittu / kysytty, ei vastausta" Samulin arvion rinnalla.
  - Tulostaulun "Järjestelmä ja Samuli" -kortissa on oma taulukko puhelinvastauksille:
    - vastatut yöt;
    - samaa ja eri mieltä järjestelmän kanssa;
    - paikoin-vastaukset;
    - kysytyt yöt ilman vastausta;
    - yöt, joilla Samulin kuittaus ja puhelinvastaus ovat eri mieltä.
  - Vastaus näkyy viimeistään seuraavan aamun yöpaketissa.
- **Testikysely:** Actions → "Aamukyselyn testi" → Run workflow.
  - Testikyselyn otsikko alkaa "TESTI", ja vastaukset menevät vastaukset.json-tiedoston testi-listaan.
  - Testivastaukset eivät mene totuuteen.
- **Aamuajon kehote ei muutu.** Yöpaketin rakennus lukee vastaukset itse, joten Coworkille ei tarvitse ilmoittaa.

**Jälkiajo 3.11.–19.12.**
- Kysely olisi lähtenyt 25 yönä 39 lumettomasta yöstä (3.11.–18.12. ilman lumijaksoa 10.–16.12.).
- Aurausehto pudotti pois kaksi lumetonta yötä:
  - 3.11. (auraus 8 min);
  - 17.12. (auraus 40 min klo 23.18–23.56). Tämä oli lähtöyö, jolta varjokomento antoi toimenpiteen klo 18.
- Lumijakson 7 yötä jäivät pois, kuten pitikin.
- Jos lyhyt auraus (esim. alle 100 min) ei estäisi kyselyä, kysely olisi lähtenyt 27 yönä. Raja on Samulin päätettävä.

**Tarkistus**
- Uusi testi aamukysely.test: 33 tarkistusta.
  - ehdot ja kellonajat;
  - lumiyö;
  - viestin muoto ja napit;
  - ei kahta kyselyä samasta yöstä;
  - epäonnistunut lähetys yritetään uudelleen;
  - vastausten suodatus ja tuplat;
  - Samulin vastaus voittaa;
  - totuus ennallaan.
- Päivystyskirja selaimessa (puhelimen leveys, testivastaukset):
  - rivit "Päivystäjä (puhelin): paikoin" ja "kysytty, ei vastausta" näkyvät;
  - tulostaulun puhelintaulukko laskee oikein;
  - ei virheitä eikä vaakavieritystä.
- Testit: säännöt 1 512 tapausta ennallaan; totuus, suola, tilanne, tm ja ilmoitus ok.

**Käyttöönotto**
- Samuli lisää Vantaakeli-säilöön salaisuuden NTFY_VASTAUS (Settings → Secrets and variables → Actions → New repository secret).
  - Arvo on satunnainen aiheen nimi, jota ei tilata ntfy-sovellukseen.
- Sen jälkeen Samuli ajaa "Aamukyselyn testi" ja kokeilee napit puhelimella, myös iPhonella.
  - ntfy:n ohjeet eivät kerro, toimivatko http-napit iPhonen sovelluksessa.

**Palautus**
- Poista salaisuus NTFY_VASTAUS. Kysely ja vastausten luku loppuvat heti.
- Vaihtoehtoisesti aseta koodissa `AK_KAYTOSSA = false` (collector/collect.mjs).
- Jo tallennetut vastaukset jäävät tiedostoon. Niiden tarve-tieto ei vaikuta totuuteen.

## 19.12.2026: Päätöslaatikko vs. varjokomento – selvitys ja sääntötesti (pl1)
Ei muutosta. Säännöt, kelisivu, puhelin ja aamuajon kehote ennallaan. Samuli päättää muutoksesta tammikuun kierroksella.

**Miksi**
- Tavoite on paras mahdollinen ennuste siitä, tarvitseeko lähteä töihin.
- Coworkin taulukon mukaan 24.11.–18.12. sivun päätöslaatikko lähti 9 kertaa, ja 7 lähdöistä oli turhia. Lisäksi laatikolta meni 17.12. ohi.
- Varjokomento lähti 7 kertaa: 4 turhaa, ei yhtään ohi.

**Miksi laatikko ja varjokomento olivat eri mieltä**
- **Jäätävä sade (24.11. klo 18, 7.12. klo 22 ja 8.12. klo 18), laatikko lähti turhaan:**
  - Laatikon kortti syttyy Digitrafficin jäätävän sateen ennusteesta, kun alueen kylmimmän tieosuuden ennuste on alle −1 °C. Ilmatieteen laitoksen ennusteessa ei ollut sadetta yhtenäkään näistä illoista.
  - Kortti ei katso, onko tie kuiva tai suolattu.
  - Varjokomento laskee jäätävän sateen vain, kun aseman oma tienpinta on alle −1 °C. Asemilla tienpinta oli plussalla.
  - Lisäksi kuivan tien rajaus (dk1, 24.11.) ja suolarajaus (7.12. ja 8.12.) pitivät varjon seurannassa.
- **Liukkaudentorjunta (5.11. klo 22), laatikko lähti turhaan:**
  - Laatikon kortti nostaa kuurariskin toimenpiteeksi, kun kuuraaminen on alkanut millä tahansa asemalla.
  - Varjokomento vaatii, että kuuraaminen on alkanut juuri sillä asemalla, jolla riski on. Itäsalmella ja Keimolassa se ei ollut alkanut.
- **Kuura mahdollinen – seuraa (6.11. ja 17.12. klo 18), varjo lähti oikein:**
  - Varjokomennon toimenpide tuli Digitrafficin tiesääennusteen liukkausvaroituksesta (6.11. seitsemällä ja 17.12. neljällä asemalla).
  - Laatikossa ei ole korttia tälle varoitukselle. Laatikko näki vain kuurariskin ilman alkanutta kuuraamista ja jäi seurantaan.
  - Kuivan tien rajaus (dk1) ei ollut syy: 17.12. tie oli kostea, ja 6.11. rajausta ei vielä ollut.
  - Nykysäännöillä dk1 olisi kuitenkin todennäköisesti rajannut 6.11., koska tie oli kuiva.
  - Sama varoitus antoi varjolle turhan lähdön neljänä yönä (3.11., 7.11., 8.11. ja 19.11.), kun se oli vain 1–3 asemalla.
- Laskenta-ikkuna (10 h tai klo 08 asti) ei selitä yhtäkään eroa.

**Sääntötesti 3.11.–18.12.**
- Testi kattaa kaikki 2 209 tallennettua ajoa ja 39 yötä (ilman lumijaksoa). Lähtöjä piti tehdä 8 yönä.
- Muunnelmat:
  - A = nykyinen laatikko;
  - B = laatikon taso on varjokomennon taso;
  - C = kortti ei nosta laatikkoa varjokomennon yläpuolelle.
- Illan lähtöpäätös klo 22 (toimenpide klo 18 tai 22):

| | Lähtöjä | Oikein | Myöhässä | Turhia | Ohi |
|---|---|---|---|---|---|
| Päivystäjä (laaja suolaus klo 18–08) | 15 | 7 | 1 | 7 | 0 |
| A nykyinen laatikko | 17 | 6 | 1 | 10 | 1 (17.12.) |
| B = varjokomento | 18 | 7 | 1 | 10 | 0 |
| C laatikko enintään varjokomento | 13 | 6 | 1 | 6 | 1 (17.12.) |

- Myöhässä on kaikilla 27.11., koska olosuhde alkoi ennen ensimmäistä lähtöä.
- 24.11.–18.12. (18 yötä, 3 lähtöyötä):
  - A: 9 lähtöä, 7 turhaa, 1 ohi;
  - B: 7 lähtöä, 4 turhaa, 0 ohi;
  - C: 6 lähtöä, 4 turhaa, 1 ohi.
- **Klo 18 tallennus yksin:**
  - A: 12 lähtöä, 7 turhaa, 3 ohi;
  - B: 15 lähtöä, 8 turhaa, 1 ohi;
  - C: 10 lähtöä, 5 turhaa, 3 ohi.
- **Lumijakso 10.–16.12. (erikseen):** kaikki muunnelmat samat, 6 lähtöä ja 6 oikein.
- Luvut ovat samat kuin Coworkin taulukossa, kun Coworkin "oikein" sisältää myöhässä-lähdön ja päivystäjä lasketaan laajasta suolauksesta.
- **Muuttuvat ajot:**
  - B muuttaa 491 ajoa ja 13 yön klo 18/22 tallennusta.
  - C muuttaa 162 ajoa (vain alaspäin) ja 6 yön tallennusta.
- **C:n riski:** C laskisi myös havaintokortit varjon tasolle, kuten "Asemat hälyttävät nyt", "Lumisadetta nyt" ja Auraus.
  - Näin olisi käynyt myös kahtena lähtöyönä (14.11. ja 20.11.), mutta ei klo 18 tai 22 päätöksessä.
- **Mihin muunnelma vaikuttaisi:**
  - Puhelin ja ruudut eivät muutu missään muunnelmassa.
  - Tilannerivi muuttuisi: taso, välilehden merkki ja muutospilleri. B:ssä puhelinrivi katoaisi ja tilanneriville tarvittaisiin varjokomennon otsikko.
  - sivupaatos.json muuttuisi (taso, klo 18/22 tallennukset ja aamuvertailu), ja sen kautta Päivystyskirjan aamuvertailu.

**Tarkistus**
- Toisto:
  - `node testit/ehdotukset/pl1/ajot.mjs ../Vantaakeli origin/main ajot.json`
  - `node testit/ehdotukset/pl1/saantotesti.mjs ../Vantaakeli ajot.json`
  - Vantaakeli tarvitsee koko git-historian.
- Totuus tuottaa samat 8 lähtöyötä kuin Coworkilla.
- Yöpaketin varjokomento ja saman ajon komento.json ovat kaikissa tallennuksissa samat.
- Täysi raportti: Vantaakeli-laskenta testit/ehdotukset/pl1-saantotesti.md.
- Testit ennallaan: säännöt 1 512 tapausta, totuus, suola, tilanne, tm ja ilmoitus ok.

**Palautus**
- Mitään ei muuttunut, joten palautettavaa ei ole.
- Raportti ja skriptit (testit/ehdotukset/pl1*) voi poistaa tarvittaessa.

## 19.12.2026: Päivystyskirjan kuittaukseen "Tarvittiinko toimenpide?" (kt7)
Samulin päätös 19.12.2026. Ei sääntömuutosta: aamuvertailun totuus, kelisivu, varjokomento ja puhelin ennallaan.

**Miksi**
- Samuli on kirjoittanut viiden yön kuittaukseen, ettei ennakkosuolausta olisi tarvittu (23.11., 26.11., 6.12., 7.12. ja 8.12.).
- Aamuvertailu arvioi neljä näistä aiheelliseksi, koska olosuhde täyttyi 1–2 asemalla.
- Kuittauksen totuus lukee vain yleiskelin, joten Samulin oma arvio ei ole näkynyt missään.

**Mitä muuttui**
- **Kuittauslomake:** uusi kysymys "Tarvittiinko toimenpide?", vastauksena kyllä, ei tai en osaa sanoa.
  - Vastaukseen riittää yksi napautus, eikä kysymys ole pakollinen. Muut kentät ennallaan.
  - Sanelussa Claude täyttää vastauksen, jos se sanotaan kuvauksessa. Tarkistat sen ennen tallennusta.
- **Kuitatun yön kortti:** uusi rivi, esim. "Järjestelmä: aiheellinen · Samuli: ei tarvittu".
  - Jos arviot eroavat, rivillä lukee "eri mieltä".
  - Jos vastaus puuttuu, kortissa on valinta yhdellä napautuksella.
- **Tulostaulu:** uusi kortti "Järjestelmä ja Samuli". Siinä näkyvät määrät ja päivät öistä, joilla oltiin eri mieltä.
  - Järjestelmän mukaan olosuhde toteutui (aiheellinen tai ohi), mutta Samulin mukaan toimenpidettä ei tarvittu.
  - Järjestelmän mukaan ei tarvetta (turha tai oikein), mutta Samulin mukaan toimenpide tarvittiin.
- **Vanhat kuitatut yöt ilman vastausta:** sivu näyttää ehdotuksen yön kortissa ja tulostaulussa.
  - Ehdotus perustuu Coworkin tulkintaan Samulin tekstikentistä:
    - "ei tarvittu": 5.11., 23.11., 26.11., 29.11., 30.11., 4.12., 6.12., 7.12., 8.12. ja 9.12.
    - "tarvittiin": 6.11., 20.11. ja 22.11.
  - Ehdotus hyväksytään yhdellä napautuksella. Mitään ei tallenneta ilman hyväksyntää.
  - Hyväksytty ehdotus merkitään tietoon (tarveLahde "ehdotus").
  - Muille öille ehdotusta ei näytetä.
- **Kenttä kulkee koko ketjun läpi:**
  - Päivystyskirjan tietokanta (kuittaukset, `tarve`).
  - Viikoittainen vienti säilöön: vie_kuittaukset.py vie `tarve`- ja `tarveLahde`-kentät tiedostoon om/kuittaukset.json.
  - Keruu: kuittauksen totuudessa on mukana `tarve` tietona. Se näkyy komento.json-historiassa ja yöpaketin aamuvertailussa.
    - Jälkikäteen lisätty vastaus päivittyy vanhoille öille.
  - Yöpaketti: yön yhteenvetoon (yht) tulee aamuvertailun tulos (`res`) ja vanhojen öiden tulokset (`resHist`). Niistä Päivystyskirja näyttää järjestelmän arvion.
  - Aamuajon varmuuskopio vie kentät muuttamattomina.
  - Myös CSV-vienti, kierrosraportti, Claude-analyysi ja Kysy Claudelta saavat arvion.
- **Totuus ei muutu.** Tulostaulun osui/turha/ohi/oikein lasketaan kuten ennen.
  - Tammikuun säätökierroksella päätetään, saako Samulin "ei" muuttaa aiheellisen turhaksi (yhdessä yksittäisen lukeman kanssa).
- Aamuajon kehote ei muuttunut, joten Coworkille ei tarvitse ilmoittaa.

**Tarkistus**
- Testiyöpaketti 18.12.:
  - `res` = oikein;
  - `resHist` kattaa 46 yötä;
  - 23.11., 26.11., 6.12. ja 7.12. ovat aiheellisia ja 8.12. oikein, kuten taustassa.
- Päivystyskirja selaimessa (puhelimen leveys, tietokanta korvattu testidatalla):
  - kysymys näkyy lomakkeessa ja tallentuu (`tarve: "eos"`);
  - yön rivi "Järjestelmä: aiheellinen · Samuli: ei vastausta" ja ehdotus;
  - hyväksyntä tallentaa vain `{tarve: "ei", tarveLahde: "ehdotus"}`;
  - tulostaulun kortti laskee eri mieltä olevat yöt oikein;
  - ei virheitä eikä vaakavieritystä.
- Testit:
  - totuus.test: 4 uutta tarkistusta (tarve mukana, totuus ennallaan, jälkikäteinen päivitys, ei turhaa uudelleenkäyntiä);
  - säännöt 1 512 tapausta ennallaan;
  - suola, tilanne, tm ja ilmoitus: ok.

**Palautus**
- Revertoi kt7-muutos Vantaakeli-laskennassa (kirja/kirja.html, kirja/rakenna.py, kirja/vie_kuittaukset.py, collector/collect.mjs ja testit/totuus.test.mjs) ja julkaise Päivystyskirja uudelleen.
- Tietokantaan jo tallennetut `tarve`-vastaukset jäävät talteen, mutta niitä ei näytetä. Ne eivät vaikuta mihinkään.

## 19.12.2026: Tilanteen vanhat kokeilut pois (vk2)
Samulin päätös 19.12.2026. Ei sääntömuutosta: indeksi, sivun tasot, varjokomennon oma päätös ja puhelin ennallaan.

**Mitä muuttui**
- **Säätökierroksen 2 varjot lopetettu.** Keruu ei enää laske eikä tallenna niitä varjokomentoon (komento.json, klo 18/22 tallennukset ja aamuvertailu).
  - **p1 "Klo 22 rajaus, uusi tarkistus klo 00/02":** ei hyötyä (Coworkin vertailu, 33 yhteistä yötä). Klo 00 ja 02 tallennukset lopetettiin samalla, koska niitä käytti vain p1.
  - **tm "Indeksi oman tienpintamallin ennusteella":** oma malli on ollut sivun indeksissä 1.12. alkaen, joten varjo oli sama kuin sivu.
  - **km "Kuura opitusta erotuksesta":** kuurapistemalli lopetettiin 8.12.
- **Tilanne, Varjokomento-osio:** "Säätökierroksen 2 varjot (v18, vertailua varten)" -kappale on poistettu. Tulostaulusta on poistettu p1-, tm- ja km-rivit; varjokomennon oma rivi jää.
- **Osion kuvaus korjattu.** Ennen: "Kokeilu: … · ei ohjaa mitään". Nyt: "Sivu ehdottaa illan toimenpiteet liukkausindeksin perusteella (tallennus klo 18 ja 22). Puhelimen toimenpideviesti tulee tästä. Aamulla ehdotusta verrataan asemien mittauksiin ja urakan toteumiin."
- **Päivystyskirja:**
  - "Järjestelmän arvio tältä yöltä" ei enää näytä Varjo v18 -rivejä.
  - Yön yhteenveto (yht) ja yöpaketin aamuvertailu eivät enää sisällä varjojen tuloksia.
  - Aamuajon kehote ei muuttunut.
- **Ennallaan:**
  - Vanha k2-historia (komento.json history[].k2 ja data/komennot/) jää dataan, mutta sitä ei näytetä.
  - Dt-ero-rivi ("oma tienpintamalli ennustaa yli +1,0 °C") käyttää edelleen aseman alinta oman mallin tienpintaa. Arvo lasketaan nyt suoraan sivun indeksistä, kun se ennen tuli tm-varjosta.

**Tarkistus**
- Keruu ajettiin rinnakkain vanhalla ja uudella koodilla samoilla tiedoilla (19.12. klo 16.47):
  - varjokomennon ehdotus, historia, aamuvertailu ja sivupaatos täsmälleen samat;
  - alin oman mallin tienpinta kaikilla 12 asemalla sama (esim. Brobölentie +0,7 °C, Vantaankoski +1,0 °C).
- Sivu: Varjokomento-osiossa ei varjoja; tulostaulussa vain "Varjokomento (nykyiset säännöt) 8 / 1 / 11 / 40".
- Päivystyskirja: vanhalla yöllä 14.12. Varjo v18 -rivit eivät näy.
- Testit:
  - totuus.test: 4 uutta tarkistusta;
  - säännöt 1 512 tapausta ennallaan;
  - suola, tilanne, tm ja ilmoitus: ok;
  - näkymätesti 34/34.

**Palautus**
- Revertoi vk2-muutos Vantaakeli-laskennassa (collect.mjs, laskenta.html, kirja/kirja.html ja kirja/rakenna.py).
- Varjot alkavat taas laskeutua seuraavasta keruuajosta. Väliltä puuttuvia öitä ei lasketa jälkikäteen.

## 19.12.2026: Oman tienpintamallin yöversio Tilanteeseen (ty2, säännöt v26)
Samulin päätös 19.12.2026, sääntömuutos ilman kierrosta. Coworkin taustatiedostoa `claude/ty2_yoversio_pyynto_2026-12-19.md` ei löytynyt mistään säilöstä; toteutettu Samulin viestin mukaan.

**Mitä muuttui**
- Klo 14–22 Tilanne katsoo seuraavaan klo 08:aan asti. Yli 12 h päässä olevilla tunneilla ei ole ollut tienpintaennustetta: tienpinta arvioitiin ilman lämpötilasta.
- Nyt nämä tunnit saavat tienpinnan oman tienpintamallin yöennusteesta (Tiesää-arkisto tm/yo/latest.json). Se päivittyy arkistoajossa :11 ja :41 kuten tm/latest.json.
- **Käyttö asemittain:** oman mallin +12 h ennusteesta yöennusteen +15 h ja +18 h arvoihin, tunneittain suoraan viivaan.
  - Säännöt ovat samat kuin oman mallin tunneilla: kuura 4 / 8 °C·h, märkä tie -vara +1,5 °C.
- **Taso ennallaan:** yli 12 h tunneista enintään seuranta ja raidoitus nauhassa kuten ennen. Raja arvioidaan tammikuun kierroksella.
  - Myöhemmin-rivi ja riskin alku voivat nyt näyttää tienpintaan perustuvan riskin.
- **Varaketju asemittain (yli 12 h tunnit kuten ennen, ilman lämpötilasta):**
  - yöennustetta ei ole tai se on yli 75 min vanha;
  - asema puuttuu yöennusteesta;
  - asema on oman mallin varaketjulla. Nyt näin on Pirkkolalla (1034, ei mallissa) ja Keimolalla (1041, tienpinta pois hälytyksistä). Keimola on yöennusteessa, mutta sivu ei käytä sitä.
- **Lähteet-rivi** "Oma tienpintamalli" kertoo myös yöennusteen iän, esimerkiksi "päivitetty 24 min sitten · 10/12 asemaa · yöennuste 24 min sitten". Uutta riviä ei tullut.
- Miksi?-teksti ja ennustetaulukon tienpinta kertovat yöennusteen tunnit ("oman mallin yöennuste").
- Koskee myös Herttoniemeä (1004 ja 1115 ovat mallissa). Salo ennallaan, koska siellä ei ole mallin asemia.
- **Ennallaan:** puhelin, varjokomento, aamuvertailu ja klo 18/22 tallennukset. Keruu ei käytä yöennustetta, ja sivupaatoksen 10 h ikkuna ei ulotu yli 12 h:n.

**Sääntötesti ennen käyttöönottoa (5.–18.12., klo 14–21 ajot, Tiesää-arkiston jälkiajo)**
- Ajoja oli 112 ja asemalaskentoja 1 120. Ajossa olivat 11 sivun asemaa (Pirkkola puuttuu jälkiajosta; sillä ei ole mallia, joten se ei muuttuisi).
- **Riskin alku, Myöhemmin-rivi ja taso eivät muuttuneet yhdessäkään ajossa.**
  - Taso: toimenpide 80, seuranta 14 ja ei 18, sama ilman yöennustetta ja sen kanssa.
  - Toimenpideajoissa riski alkoi jo 12 h sisällä.
  - Seuranta-ajoissa ensimmäinen riskitunti oli sama molemmilla.
- **Asematasolla** yöennusteen tunteja oli 6 720. Indeksi ≥ 50 ilman yöennustetta 1 753 tunnissa, yöennusteella 1 948:
  - nousi 50:een tai yli 236 tunnissa (lähes kaikki kuura aamulla klo 06–10);
  - laski alle 50:n 41 tunnissa.
- **Aseman oma riskin alku** muuttui 6 laskennassa, kaikki 6.12. illan ajoja:
  - Jakomäki, Kytömaa, Ilola ja Porttipuisto: ei riskiä → kuuraa 7.12. klo 06–08.
  - Olosuhdetta ei toteutunut Jakomäellä, Kytömaalla eikä Ilolalla.
  - Porttipuistossa märkä tie pakkasella alkoi klo 05.47, ennen ennustettua riskin alkua.
  - Sivun taso oli jo toimenpide muiden asemien vuoksi.
- **Yöennusteen osuvuus (klo 14–20 laaditut):**
  - +15 h: MAE 0,52 °C; Digitraffic +12 h 1,15 °C.
  - +18 h: MAE 0,58 °C; Digitraffic +12 h 1,50 °C.
  - Tapauksia, joissa tie ≤ 0 °C ja ennuste ≥ +1 °C: +15 h yksi (Keimola 17.12., jota sivu ei käytä); +18 h kaksi (Sipoonlahti 6.12. ennuste +1,5 / mitattu −0,1; Porttipuisto 17.12. +1,0 / −0,1).
- Toisto: Vantaakeli-laskenta testit/ehdotukset/ty2-saantotesti.md.

**Testit**
- tm.test.mjs:
  - yöennusteen tunnit lineaarisesti +12 → +15 → +18 h;
  - yöennusteen tunnit pysyvät suuntaa-antavina;
  - tunnit +12 h asti ennallaan;
  - vanha tai puuttuva yöennuste ja asema ilman tm:ää → vanha arvio.
- saannot.test: 1 512 tapausta ennallaan (vertailukohta päivitetty v26:een).
- Muut testit ok: suola, tilanne, ilmoitus, totuus ja näkymätesti 34 näkymää.

**Palautus**
- Vantaakeli-laskenta: laskenta.html `tmArg(slip.tm, st.id, slip.tmYo)` → `tmArg(slip.tm, st.id)`. Tämä yksin poistaa yöennusteen käytöstä.
- Kokonaan: revertoi ty2-muutos (saannot.js `RULES_VERSION = 'v25'`, laskenta.html, testit/tm.test.mjs ja odotettu.json).

## 18.12.2026: Keimolan lumi/jää anturilla pois totuudesta (kt6b) ja yksi totuusversio (tv1)
Samulin päätös, kt6:n jatko. Ei sääntömuutosta: indeksi, sivun tasot, hälytysrajat ja puhelinviestit ennallaan.

**Mitä muuttui**
1. **Keimola (1041):** lumi/jää anturilla ei ole Keimolalla olosuhde (S′ eikä D).
   - Ehto käyttää Keimolan tienpintaa ja tienpinnan tilaa, jotka ovat olleet pois hälytyksistä kierroksesta 2 alkaen.
   - Keimolalla totuutena on nyt vain mitattu liukas (kitka).
2. **Totuusversio yhtenäistetty:** yötiedostojen tv oli "DS", vaikka sivupaatos ja yön uudelleenlaskenta olivat "DS2".
   - Nyt kaikki ovat samaa versiota DS3: yötiedosto (tv ja l1), varjokomennon aamuvertailu ja sivupaatos.
   - Vanha "DS"-yötiedosto kelpaa edelleen, kunnes se on laskettu uudelleen.
   - Seuraava täysi keruuajo laskee yöt, aamuvertailut ja sivupaatos-historian kerran uudelleen.

**Vaikutus (paikallinen uudelleenlaskenta 3.11.–17.12., 45 yötä)**
- Muuttuneita asemaöitä on 7, kaikki Keimolaa: 22.11. ja 10.–15.12.
- Joka yönä olosuhde on edelleen mitattu liukas. Vain "lumi/jää anturilla" poistui olosuhteiden luettelosta.
- Keimolan olosuhteen alku siirtyi kolmena yönä kitkan alkuun:
  - 22.11. klo 03.47 → 04.17;
  - 11.12. klo 18.17 → 00.17;
  - 12.12. klo 18.17 → 18.47.
  Yön olosuhde alkoi kaikkina näinä öinä muilla asemilla jo aiemmin tai samaan aikaan.
- Tulokset eivät muutu:
  - Sivun päätös S′: oikein 23, aiheellinen 18, ohi 2, turha 2.
  - D: oikein 20, aiheellinen 16, ohi 7, turha 2.
  - Yöarvio: oikein 21, jo alkanut 10, ajoissa 8, turha 4, myöhässä 1, ohi 1.
- Kaikkien 69 yötiedoston tv ja l1 ovat uudelleenlaskennan jälkeen DS3.

**Testit**
- totuus.test.mjs:
  - Keimolan lumi/jää ei ole olosuhde;
  - lumi/jää ja kitka → vain mitattu liukas;
  - totuusversiot ovat yksi DS3, ja tvDS hyväksyy DS:n ja DS3:n.
- Muut testit (säännöt 1 512 tapausta ennallaan, tilanne, ilmoitus, suola, tm): ok.

**Palautus**
- Revertoi kt6b/tv1 Vantaakeli-laskennassa ja keli-data.yml:n pd1-ehto.
- Totuusversio palaa: yötiedostot DS, uudelleenlaskenta ja sivupaatos DS2. Seuraava täysi ajo laskee historian kerran uudelleen.

## 18.12.2026: Kierros 3b, Samulin päätökset
Sääntömuutos vain kohdassa 2 (puhelin). Liukkausindeksi, sivun tasot ja hälytysrajat ennallaan.

### 1. RoadSurf lopetettu (rs0)
**Mitä muuttui**
- Keruu ei enää hae RoadSurfia. RoadSurf-työnkulku (varjoajo) ja ajastimen käynnistys kerran tunnissa (:27) poistettu.
- Pois myös:
  - havaintotiedoston sarakkeet rsidx2, rsidx6, rsidx12 ja rswhy6;
  - data/roadsurf.json ja data/roadsurf-verif.json;
  - varjokomennon RoadSurf-tiedot ja varjoindeksi.
- Varjokomennon seurantataso ei enää nouse RoadSurfin kuura-, jää- tai lumiennusteesta.
- Sivulta pois:
  - meteogrammin RoadSurf-käyrä;
  - ennustetaulukon RoadSurf- ja varjoindeksisarakkeet;
  - tienpintaennusteiden vertailu;
  - varjokomennon RoadSurf-sarake ja varjoindeksirivit.
- Päivystyskirjan Seurannasta pois "Mallivertailu: RoadSurf, Digitraffic ja sääntö".
- dt-ero ("Vain Digitraffic ennustaa jäätä") vertaa nyt vain omaan tienpintamalliin.
- Vanhat roadsurf-2026-10/11/12.csv jäävät säilöön.
- Joulukuun havaintotiedosto obs-2026-12.csv kirjoitetaan seuraavassa ajossa ilman rsidx-sarakkeita. Joulukuun rsidx-arvot jäävät vain git-historiaan.

**Palautus**
- Revertoi rs0 Vantaakeli-laskennassa.
- Palauta Vantaakelissä .github/workflows/roadsurf.yml, ajastimen :27-rivit sekä data/roadsurf.json ja roadsurf-verif.json git-historiasta.

### 2. Puhelin: "Asema mittaa liukasta" vain hiljaisen jakson jälkeen (np4b, sääntömuutos)
**Mitä muuttui**
- Viesti lähtee vain, jos millään Vantaan asemalla ei ollut mitattua liukasta edellisen 6 h aikana.
- Mitattu liukas määritellään kuten ennen: kaksi peräkkäistä lukemaa kitka alle 0,6, ristiriitarajaus kuten nyt.
- Vuorokausi 18–18, kiintiö ja toimenpideviesti ennallaan.

**notifyPlan uudelleen 1.11.–18.12. (2 310 ajoa):** ennen 11 viestiä, nyt 6.

| Viesti | Ennen | Nyt |
|---|---|---|
| 21.11. klo 00.47 Brobölentie | lähti | lähtee |
| 22.11. klo 08.47 Itäsalmi | lähti | lähtee |
| 23.11. klo 03.47 Ilola | lähti | lähtee |
| 28.11. klo 03.17 Itäsalmi | lähti | lähtee |
| 28.11. klo 18.17 Itäsalmi | lähti | **ei** (Itäsalmi liukas yhtäjaksoisesti 03.17 alkaen) |
| 29.11. klo 07.17 Itäsalmi (kitka 0,59) | ei (vuorokauden kiintiö käytetty 28.11. klo 18.17) | **uusi** (yli 6 h edellisestä liukkaasta) |
| 10.12. klo 22.47 Keimola | lähti | lähtee |
| 11.–15.12. klo 18.17 (useita asemia) | lähti joka ilta | **ei** (liukas jatkui edellisestä yöstä) |

- Coworkin simulaatioon verrattuna eroja on kolme:
  - 28.11. klo 18.17 jää pois;
  - 29.11. klo 07.17 tulee uutena;
  - 15.12. oli Coworkin jakson ulkopuolella.

**Testit:** ilmoitus.test.mjs (np4b ja il1: lähettämätön viesti ei hiljennä seuraavaa ajoa), kaikki ok. Toistoajo: testit/ehdotukset/np4b.

**Palautus:** revertoi np4b Vantaakeli-laskennassa. Kentät `slipLast` jäävät komento.json:iin, eivätkä ne haittaa.

### 3. Keimolan (1041) tienpinta pois totuudesta (kt6)
**Mitä muuttui**
- Keimolalla kuura ja märkä tie pakkasella eivät ole olosuhde (S′ eikä D).
- Mitattu liukas (kitka) ja lumi/jää anturilla lasketaan edelleen (lumi/jää poistettu myöhemmin, kt6b).
- Yötiedostot, aamuvertailut ja sivupaatos-historia lasketaan uudelleen seuraavassa täydessä ajossa (totuusversio DS2).

**Muuttuneet asemayöt (Keimola, 3.11.–17.12.)**
- Olosuhde poistui 14 yöltä:
  - kuura: 3.11., 6.11., 8.11. (myös märkä), 14.11. (myös märkä), 3.12.;
  - märkä tie pakkasella: 20.11., 21.11., 27.11., 28.11., 29.11.;
  - D: 17.12. märkä (S′:ssä jäännössuola).
- Vain "lähellä rajaa" poistui: 5.11., 24.11., 25.11., 26.11., 4.12., 9.12.
- Märkä tie pakkasella poistui, mutta mitattu liukas jää olosuhteeksi: 22.11., 10.–15.12.

**Sivun päätös (S′), paikallinen uudelleenlaskenta, 45 yötä**
- Ennen: oikein 21, aiheellinen 18, ohi 4, turha 2.
- Nyt: oikein 23, aiheellinen 18, ohi 2, turha 2.
- 3.11. ja 8.11. ohi → oikein.
- Jäljelle ohi: 17.12. ja 28.11. 28.11. on Itäsalmen mitattu liukas klo 18.17, joka on yöarviossa "jo alkanut".
- D: oikein 20, aiheellinen 16, ohi 7, turha 2.

**Keimolan lumi/jää anturilla, Samulin päätettäväksi**
- 7 yötä: 22.11. (klo 03.47), 10.12. (klo 22.17), 11.–15.12. (klo 18.17).
- Kaikki samoina öinä kuin Keimolan mitattu liukas, joten poisto ei muuttaisi näiden öiden tulosta.
- Lumi/jää anturilla -ehto käyttää Keimolan tienpintaa (tie enintään +1 °C), joka on epäluotettava.

**Palautus**
- Revertoi kt6 Vantaakeli-laskennassa.
- Totuusversio palaa DS:ään, ja seuraava täysi ajo laskee historian takaisin.

### 4. Yöarvion luokka (ya1, vain arvio, sivu ei muutu)
**Mitä muuttui**
- sivupaatos.json:iin ja Päivystyskirjan yöhön (rivi "Yöarvio") tulee luokka ja ennakko tunteina.
- Luokat:
  - **jo alkanut:** olosuhde näkyy illan ensimmäisessä ajossa (klo 18 tallennuksen ajossa tai ennen);
  - **ajoissa:** sivun ensimmäinen toimenpide ennen olosuhteen alkua;
  - **myöhässä:** toimenpide vasta alun jälkeen;
  - **ohi:** olosuhde ilman toimenpidettä;
  - **turha:** toimenpide ilman olosuhdetta;
  - **oikein:** ei kumpaakaan.
- Jatkossa tallennetaan sivun ensimmäinen toimenpidehetki klo 14 alkaen ja ensimmäinen lähetetty puhelinviesti kellonaikoineen.
- Vanhoille öille luokka lasketaan klo 18 ja 22 tallennuksista.

**Jako 3.11.–17.12. (45 yötä) on sama kuin Coworkilla**
- Ennen Keimola-korjausta: oikein 19, jo alkanut 10, ajoissa 8, turha 4, ohi 3, myöhässä 1.
- Korjauksen jälkeen: oikein 21, jo alkanut 10, ajoissa 8, turha 4, myöhässä 1, ohi 1 (17.12.).
- Esimerkkejä:
  - 20.11. ajoissa 13,5 h;
  - 6.12. ajoissa 11,5 h;
  - 27.11. myöhässä 0,5 h.

**Testit:** totuus.test.mjs (ya1 ja kt6). Päivystyskirjan Yöarvio-rivi tarkistettu selaimessa.

**Palautus:** revertoi ya1 Vantaakeli-laskennassa ja keli-data.yml:n pd1-askeleen tp14/puh-lisäys. Kentät jäävät sivupaatos.json:iin, eivätkä ne haittaa.

### 5. Tiekohdat 12 h -lista pois (tk0)
- Liukkausennusteen "Ensimmäiset riskit" -paneelista poistettu lista "Tiekohdat 12 h". Ensimmäiset riskit asemittain jäävät.
- **Palautus:** revertoi tk0 Vantaakeli-laskennassa.

### 6. Oppiva malli om lopetettu
- Keruussa, sivulla ja Päivystyskirjassa ei ollut om/latest.json- tai om/verif.json-hakuja.
- Päivystyskirjan ohjeesta poistettu maininta oppivan mallin tarkistuksesta.
- Seurannan "Mitä malli on oppinut" jää: se näyttää keruun opitun tienpintakorjauksen (learn.json), joka on käytössä indeksissä. Se ei näytä om:ää.
- Kuittausten tallennus ennallaan.
- **Palautus:** revertoi muutos kirja.html:ssä.

**Testit (kaikki kohdat):**
- saannot.test: 1 512 tapausta ennallaan.
- tilanne, ilmoitus, totuus, suola ja tm: ok.
- Näkymätesti: 34 näkymää ok.
- Pohdinta ajettu paikallisesti ilman virheitä.

**Aamuajon kehote ei muuttunut.**

## 18.12.2026: Päivystyskirjan aamuvienti tarkistaa kaikki kolme osaa (pk6)
Coworkin havainto 18.12. Ei sääntömuutoksia.

**Syy**
- 18.12. tietokannassa oli yöltä 14.12. yhteenveto (yht), mutta yön paketti (yot) ja kuvat puuttuivat, joten sivu jäi tilaan "Ladataan yötä…".
- Yön 15.12. paketti oli klo 08.27 tehty versio ilman aamuvertailua (eval null). Repossa oli jo klo 08.57 uusittu versio, jossa aamuvertailu on.
- Sama vika oli jo 8.–13.12. Ajastettu aamuajo näkyi onnistuneena, koska se tarkisti lopuksi vain yhteenvedon.
- Cowork vei 14.12. ja 15.12. repon paketeista 18.12. klo 19.04.

**Mitä muuttui**
1. **Aamuajon kehote** (kirja/aamuajo.md, Päivystyskirjan Ohje-välilehti):
   - Jos paketista puuttuu aamuvertailu, odotetaan 10 min ja kloonataan uudelleen, enintään 3 kertaa. Jos se puuttuu yhä, paketti viedään silti ja viestiin tulee rivi "Aamuvertailu puuttuu yön YO paketista."
   - Lopuksi tarkistetaan kaikki kolme dokumenttia: yot, kuvat ja yht. Puuttuva yot tai kuvat viedään kerran uudelleen omalla kirjoituksellaan. Jos se puuttuu yhä, viestiin tulee rivi "Viemättä: …" ja syy.
   - Pakettikoko päivitetty: yö 200–240 kt, kuvat noin 110–135 kt.
2. **Päivystyskirja-sivu:**
   - Jos yön yhteenveto on mutta paketti puuttuu, aamunäkymä ja Seuranta näyttävät "Yön paketti puuttuu – aja aamuajo uudelleen.", eivätkä jää tilaan "Ladataan yötä…".
   - Jos paketin haku epäonnistuu, sivu kertoo sen ja pyytää päivittämään.

Cowork päivittää ajastetun tehtävän uuteen kehotteeseen. Se on sivun Ohje-välilehdellä, kun sivu on julkaistu.

**Testit**
- Sivu selaimessa tietokantatyngällä:
  - yht on ja yot puuttuu → "Yön paketti puuttuu – aja aamuajo uudelleen.";
  - haku epäonnistuu → "Yön paketin haku epäonnistui.";
  - oikea paketti (13.12.) → normaali aamunäkymä;
  - ei sivuvirheitä.

**Palautus**
- Revertoi pk6 Vantaakeli-laskennassa ja julkaise Päivystyskirja uudelleen (kirja/julkaise.py).
- Palauta Coworkin ajastettuun tehtävään edellinen kehote.

## 14.12.2026: Päivystyskirjan yöpaketti vasta yön päätyttyä (pk5)
Coworkin havainto 14.12. Ei sääntömuutoksia.

**Syy**
- kirja.yml:n oma ajastus (06.25 ja 06.55 UTC) käynnistyi GitHubissa 12–17 h myöhässä, esimerkiksi 10.12. klo 23.06 ja 13.12. klo 21.55 UTC.
- Kun myöhästynyt ajo osui Suomen keskiyön jälkeen, "eilen" oli käynnissä oleva yö. Paketti tehtiin kesken yön, ja aamun ajastinajot ohittivat sen ("Paketti on jo tehty").
- Öiden 10.–13.12. paketit rakennettiin klo 00.27–01.44. Niistä puuttuivat aamuvertailu, sivun tulos ja varjokomento 18/22, ja toteumat ja kuvat olivat vain keskiyöhön asti.

**Mitä muuttui**
1. kirja.yml: ajo ilman päivämäärää tekee vain päättyneen yön: YO = (nyt Suomen aikaa − 8 h 17 min) − 1 vrk.
   - Ajastinajo klo 08.27 tekee edellisen yön kuten ennen.
   - Myöhästynyt ajo keskellä yötä osuu jo tehtyyn yöhön ja ohittaa.
   - Oma ajastus jää varalle. Käsin annettu päivämäärä toimii kuten ennen.
2. Yöt 10.–13.12. tehtiin uudelleen 14.12. klo 21.32–21.37 UTC. Nyt niissä on aamuvertailu, sivun tulos, varjokomento (18, 22, 00, 02) ja koko yön toteumat:

   | Yö | Ennen | Nyt |
   |---|---|---|
   | 10.12. | suola 2, aura 1 | suola 4, aura 3 |
   | 11.12. | suola 1, aura 1 | suola 2, aura 2 |
   | 12.12. | ei ajoja | aura 1 |
   | 13.12. | suola 1, aura 1, hiekka 1 | suola 3, aura 1, hiekka 2 |

   Digitraffic antoi vielä 10.12. illan ajoreitit.
3. Päivystyskirjan tietokanta:
   - Aamuajo oli vienyt öiltä 10.–13.12. vain yölistan rivin (yht), ei yön pakettia (yot) eikä kuvia, kuten jo 8.–9.12. Sivu jäi siksi näillä öillä tilaan "Ladataan yötä…".
   - Uudet paketit vietiin sivulle käsin: yot ja kuvat uusina dokumentteina, yht versiolukolla.
   - Kuvaluokitukset osuvat samoihin kuviin, ja tarinoita ei ollut, joten ne jäivät ennalleen.

**Testit**
- Yön valinta eri käynnistyshetkillä (UTC):
  - 11.12. 06.27 ja 06.57 → 10.12.;
  - 11.12. 06.16 → 9.12.;
  - myöhästyneet 10.12. 23.06, 11.12. 23.43, 12.12. 00.00, 12.12. 22.28 ja 13.12. 21.55 → valmis yö (ohitus);
  - kesäaika 11.6. 05.20 → 10.6.
- Neljä uusintaa onnistui. YAML jäsentyy.

**Lisäys 15.12.2026 (Astran katselmus ja Coworkin tarkistus)**
1. **Pakettien koko.** pk4:n kokoraja (240 000 tavua, karsintajärjestys ajoviivat → ajokerroiksi → toimenpiteet tiiviiksi → seuranta → koko Suomen kausi) on jo rakenna.py:ssä ja toimii jokaisessa ajossa, myös uusinnoissa. Lisäkarsintaa ei tarvittu.

   | Yö | Vajaa (keskiyöhön) | Koko yö | Karsittu koko yöstä |
   |---|---|---|---|
   | 10.12. | 159 881 t | 230 017 t | ajoviivat, ajokerroiksi |
   | 11.12. | 180 650 t | 236 343 t | edellisten lisäksi toimenpiteet tiiviiksi, seurannan jälkitarkistus ja tienpintaosuma |
   | 12.12. | 138 742 t | 203 822 t | – |
   | 13.12. | 212 122 t | 234 614 t | ajoviivat, ajokerroiksi, toimenpiteet tiiviiksi |

   - Kaikki ovat alle 240 000 tavun, joten ne mahtuvat sivun tietokannan 256 KiB:n rajaan (262 144 t).
   - Kuvat ovat omissa dokumenteissaan (116–133 kt).
   - 11.12. ei siksi näytä Seuranta-osan jälkitarkistusta eikä tienpintaosumaa.
2. **Ohitus vain valmiista paketista.** Ajo ilman päivämäärää ohittaa yön vain, jos olemassa olevassa paketissa on aamuvertailu (eval ei null) ja se on tehty yön päätyttyä (seuraavana aamuna klo 08 jälkeen Suomen aikaa). Muuten paketti tehdään uudelleen.
   - Kokeiltu repon paketeilla:
     - uusitut 10.–13.12. → ohitus;
     - samojen öiden vajaat versiot → uudelleen;
     - puuttuva paketti → uudelleen.
   - Repon 41 yöstä 40 on valmiita. 1.12. on tehty 2.12. klo 05.02 ilman aamuvertailua. Ajastettu ajo katsoo vain viimeisintä päättynyttä yötä, joten 1.12. ei uusiudu itsestään; sen voi tehdä käsin (yo=2026-12-01).

**Palautus**
- Revertoi kirja.yml-muutos: `YO=$(TZ=Europe/Helsinki date -d yesterday +%F)`.
- Ohitusehto (15.12.): palauta rivi `if [ -z "$IN_YO" ] && [ -f "data/kirja/yo-$YO.json" ]; then echo "skip=1" …; fi`.
- Uusitut paketit voivat jäädä, koska ne ovat täydellisempiä kuin vanhat. Vanhat vajaat versiot ovat git-historiassa.

## 10.12.2026: Muutospilleri vertaa samoja tunteja (mk1b)
Coworkin tarkistus 9.12. löysi virheen mk1:stä: pilleri näytti väärän vihreän rivin "riski alkaa myöhemmin", vaikka ennuste ei muuttunut. Säännöt (v25), indeksi, puhelin ja varjokomento pysyvät ennallaan.

**Syy**
- Klo 18 / 22 tallennus laski riskin alun, alimman tien ja riskiasemat tunneista tallennushetkestä klo 08:aan.
- Nykytila laski ne tunneista nykyhetkestä klo 08:aan.
- Kun kello kulki, menneet tunnit putosivat vain nykytilasta, joten:
  - riskin alku myöhentyi itsestään (esim. riski klo 22–06: klo 01.35 "riski alkaa myöhemmin: klo 02.00 (oli klo 22.00)");
  - alin tie lämpeni itsestään, kun kylmin tunti oli ohi;
  - slotin riskiasemiin laskettiin asemat, joiden riski oli jo ohi.

**Mitä muuttui**
1. Klo 18 ja 22 tallennukseen tulee tuntisarja tallennushetkestä klo 08:aan. Siinä on jokaiselle asemalle tienpinta (Keimolan tienpinta pois) ja indeksi.
   - Sarja tallentuu vain slotteihin, ei nykytilaan eikä historiaan.
2. Vertailu laskee alimman tien, riskin alun ja riskiasemat sekä tallennuksesta että nykytilasta vain tunneista, jotka ovat molemmissa ja jäljellä nykyhetkestä. Jos yhteisiä tunteja ei ole, pilleriä ei näytetä.
3. Tallennukset ilman sarjaa (ennen tätä korjausta tallennetut) vertaavat vain tasoa.
4. Teksti "riski alkaa klo 02.00 (ei riskiä)" on nyt "riski alkaa klo 02.00 (klo 22 ei riskiä)". Erittelyssä on lisäksi rivi "Verrattu samoja tunteja: klo 23.00–08".

**Testit**
- tilanne.test.mjs, 15 uutta tapausta, kaikki läpi:
  - sama ennuste koko yön → ei pilleriä klo 23.00, 23.35 ja 01.35;
  - kylmin tunti ohi → ei pilleriä;
  - vanha laskutapa antoi samassa tilanteessa väärän "myöhemmin"-rivin;
  - riski oikeasti myöhentyy ja aikaistuu jäljellä olevalla ajalla → pilleri;
  - riski ilmaantuu → "(klo 22 ei riskiä)";
  - oikea kylmeneminen → pilleri;
  - ei yhteisiä tunteja → ei pilleriä;
  - tallennus ilman sarjaa → vain taso.
- mk1:n aiemmat 18 tapausta läpi.
- Muut testit läpi: saannot (1512 ennallaan), ilmoitus, suola, tm, totuus, näkymät (34) ja XSS (0 eroa).
- julkaise.mjs: ei //#-merkintöjä eikä vientiä julkisessa sivussa.
- Laskentasivulla live-datalla, kello asetettuna klo 21:een:
  - sama sarja → ei pilleriä;
  - 0,8 °C kylmempi → "Klo 18 jälkeen: alin tie −0,8 °C".

**Palautus**
- Revertoi mk1b Vantaakeli-laskennassa ja tässä säilössä (keli-data.yml: `S.now = D`).
- Slottien `sarja`-kenttä voi jäädä; ilman korjausta sivu ei lue sitä.

## 9.12.2026: Mikä muuttui klo 18 / 22 jälkeen? (mk1)
Päätöslaatikkoon tulee yksi rivi, kun sivun oma päätös on muuttunut illan tallennuksesta. Säännöt (v25), indeksi, puhelinilmoitukset ja varjokomento pysyvät ennallaan, eikä sivu tee uusia hakuja.

**Mitä muuttui**

1. **Piirtojärjestys korjattu.**
   - Sivun ensilatauksessa ja oman tienpintamallin latauksen jälkeen päätöslaatikko piirrettiin ennen liukkaussarjoja.
   - Nyt sarjat piirretään ensin ja päätöslaatikko sen jälkeen.
   - Kun yön tiedot (sivupaatos.json) on ladattu, tilannerivi piirretään uudelleen.
2. **Klo 18 ja 22 tallennukseen kolme uutta tietoa.**
   - Tiedosto on data/sivupaatos.json; vanhat kentät pysyvät ennallaan.
   - Alin ennustettu tienpinta asemittain klo 08 asti. Se on sama tienpinta kuin indeksissä (oma malli tai varaketju), eikä Keimolan tienpintaa käytetä.
   - Riskin alku: aikaisin tunti, jolla indeksi on vähintään 50.
   - Riskiasemien määrä: asemat, joiden indeksi on vähintään 50.
   - Lisäksi tallentuu näkyvän ikkunan taso, jotta vertailu tehdään samalla ikkunalla kuin laatikko näyttää.
3. **Pilleri laskenta-aikarivin alle, vain kun jokin muuttui.**
   - Vertailukohta on sivun oma päätös, ei varjokomento:
     - klo 18.30–22.30 verrataan klo 18:aan;
     - klo 22.30–08.00 verrataan klo 22:een (varalla klo 18);
     - tallennus saa olla enintään 15 h vanha.
   - Muulloin, samoin kuin Salossa ja Herttoniemellä, pilleriä ei ole.
   - Rivi näyttää tärkeimmän muutoksen tässä järjestyksessä:
     - taso nousi (punainen) tai laski (vihreä);
     - riskin alku aikaistui tai myöhentyi vähintään 30 min;
     - alin tie muuttui vähintään 0,5 °C.
   - Esimerkkejä: "Klo 22 jälkeen: paheni (seuranta → toimenpide, alku 02.00)" ja "Klo 18 jälkeen: alin tie −1,9 °C (−0,6 → −2,5 °C)".
   - Napautus avaa erittelyn:
     - vertailuaika ja nykyhetki;
     - taso;
     - alin tie ja 2–3 eniten muuttunutta asemaa;
     - riskin alku;
     - riskiasemien määrä.
   - Napautus ei avaa eikä sulje Miksi?-laatikkoa. Seinänäytössä näkyy vain rivi, ja puhelimessa rivi rivittyy.
   - Ennen tätä muutosta tallennetuissa slotteissa ei ole uusia kenttiä, joten niistä verrataan vain taso. Täysi vertailu alkaa ensimmäisestä klo 18 tallennuksesta tämän muutoksen jälkeen.

**Testit**
- tilanne.test.mjs, 18 uutta tapausta, kaikki läpi:
  - kylmeneminen −0,6 → −2,5 °C;
  - tason nousu ja lasku (yö 8.12.: toimenpide → ei = helpotti);
  - riskin alku aikaistuu, alle 30 min ei riitä;
  - Keimola 1041 ohitetaan;
  - vanha, edellisen yön tai puuttuva slotti → ei pilleriä;
  - ennallaan → ei pilleriä;
  - vertailuajan rajat 18.29/18.30, 22.29/22.30 ja 07.59/08.00.
- Muut testit läpi: saannot (1512 tapausta ennallaan), ilmoitus, suola, tm, totuus, näkymät (34).
- julkaise.mjs: julkiseen sivuun ei päädy //#-merkintöjä eikä pohdinnan vientiä. XSS-testi: 0 eroa.
- Selaintarkistus laskentasivulla (360 px puhelin ja seinänäyttö) syötetyllä klo 22 slotilla:
  - pilleri näkyy, eikä sivu vieritä vaakasuunnassa;
  - napautus avaa erittelyn, eikä Miksi? muutu;
  - seinänäytössä erittely pysyy kiinni.

**Palautus**
- Revertoi mk1 Vantaakeli-laskennassa ja julkaise sivu uudelleen.
- sivupaatos.jsonin uudet kentät voivat jäädä: keruu ja aamuvertailu eivät lue niitä.
- Uudet kentät: tieMin, riskAlku, riskAsemat ja tasoNakyma.

## 8.12.2026: Samulin päätökset tarkistuspalautteesta (kt5)
Samulin päätökset 8.12. kt4:n neljästä avoimesta kohdasta. Säännöt pysyvät ennallaan (v25), eikä sivun indeksi muutu.

**Mitä muuttui**

1. **Päivystyskirjan joukon arvio ilman Vuosaarta.**
   - Vuosaaren asemat (1071 ja 1073) eivät enää vaikuta arvion lähtöarvoihin (indeksi ja alin tienpinta klo 18 / 22). Tämä kuuluu päätökseen po2: tie ei ole käytössä.
   - Vaikutus öihin 12.10.–8.12.: alin tienpinta muuttuu 19 päätöshetkessä 58 yöstä, ja muiden urakoiden vertailusolu vaihtuu 9 kertaa.
   - Esimerkki 7.12.: klo 18 tie +0,8 → +2,1 °C (solu "0…+2" → "+2…+4"); klo 22 tie −0,5 → +1,0 °C (solu "−2…0" → "0…+2").
   - Muutos näkyy vain Päivystyskirjassa seuraavasta yöpaketista alkaen.
2. **Puhelimen "Asema mittaa liukasta" ja kitka-anturien ristiriita.**
   - Ristiriidan muistissa on nyt sama 60 minuutin raja kuin yön totuuden laskennassa:
     - Ristiriita jatkuu vain, jos edellinen ristiriitalukema on enintään 60 min vanha.
     - Jos toinen anturi ei mittaa, muisti säilyy enintään 60 min viimeisestä ristiriidasta.
   - Ennen muisti jäi voimaan, kunnes molemmat anturit taas mittasivat, joten aseman liukas-viesti saattoi estyä pitkäksi aikaa.
   - Marras–joulukuun aineistossa tällaisia tapauksia oli 0, joten jo lähetetyt viestit eivät olisi muuttuneet.
3. **Varjokomento klo 14–18 näkee säätiedot klo 08 asti.**
   - Ennen sarjassa oli 14 tuntia, joten klo 14 komento ei nähnyt klo 03–08 eikä klo 18 komento klo 07–08.
   - Lisätunnit ovat yli 12 tunnin päässä, jossa tienpinta arvioidaan ilman lämpötilasta. Ne eivät koskaan nosta tasoa toimenpiteeseen.
   - Jälkiajo 1.–8.12. klo 14, 15, 16, 17 ja 18 (40 komentoa):
     - toimenpidetaso ja tiet ennallaan kaikissa 40:ssä;
     - urakan taso (toimenpide / seuranta / ei) ennallaan kaikissa;
     - asemien seurantataso ennallaan kaikissa;
     - huippuindeksi muuttui kerran: 3.12. klo 14 Pirkkola 79 → 82;
     - alin tienpinta ennallaan kaikissa (se otetaan alle 12 h tunneista aina, kun niitä on);
     - aamuvertailu ennallaan, koska kaikilla öillä 1.–7.12. on klo 22 komento, ja vertailu käyttää sitä.
   - Jälkiajossa FMI:n ennuste on Tiesää-arkistosta lähimmältä asemalta. Mallien yksimielisyys, oma tienpintamalli, RoadSurf ja suola eivät ole mukana. Syötteet ovat samat ennen ja jälkeen, joten ero johtuu vain lisätunneista. Skripti ja tulos: Vantaakeli-laskenta testit/ehdotukset/kt5/.
   - Sivuvaikutus: suolan tilan arvio "suola kuluu loppuun" (endFc) voi nyt löytyä myös yli 13 tunnin päästä (ennen tyhjä).
   - RoadSurf-varjoindeksi pysyy 14 tunnissa.
4. **Vanhojen öiden D-totuus (tosiD) päivittyy jälkikäteisestä kuittauksesta** samalla kuin S′-totuus.
   - Kuittausöissä D-totuus oli jo kuittauksen mukainen (st4:n jälkilaskenta), joten nyt muuttui 0 yötä. Muutos koskee jatkossa myöhässä tulevia kuittauksia.

**Testit**

- Uudet tarkistukset:
  - ristiriitamuisti (5 tapausta: jatkuu, säilyy alle 60 min, päättyy yli 60 min, uusi jakso, vanha muoto);
  - D-totuus päivittyy kuittauksesta.
- Totuus-, sääntö- (v25, 1 512 tapausta ennallaan), tilanne-, ilmoitus-, suola- ja tm-testit: ok.
- Päivystyskirjan paketti 7.12.: ok.

**Palautus**

- Revertoi kt5-commit laskentasäilöstä.
- Poista samalla tämän säilön data/komento.json-tiedostosta kenttä notify.fx (muistin uusi muoto {t0, t1}), jolloin muisti alkaa alusta vanhassa muodossa.
  - Ilman tätä palautettu koodi ei tunnistaisi jumiutunutta anturia ennen kuin käynnissä oleva ristiriita päättyy.

## 8.12.2026: Tarkistuspalautteen korjaukset (kt4)
Coworkin tarkistuspalaute kt1–kt3 (8.12.). Säännöt, indeksi, hälytykset, puhelin, varjokomento ja yön totuus pysyvät ennallaan. Kohdat, jotka muuttaisivat niitä, on kirjattu alle päätettäviksi.

**Korjattu**

1. **Päivystyskirjan Tulostaulu kaatui**, jos jokin riskiyö oli kuittaamatta (asemataulukko luki kuittausta, jota ei ollut). Kuittaamaton yö ohitetaan nyt asemataulukossa.
2. **Koko Suomen yövertailu (Tiesää-arkisto suomi.py): lumi ja märkä tie.**
   - Kun sateen intensiteetti oli 0, ohjelma käytti sadekoodia (SADE 1 tai 4) sademääränä. Lisäksi PWD-olomuoto 7 (ei sadetta) esti lumen, vaikka SADE sanoi lumi.
   - Nyt sataa, kun intensiteetti on yli 0 tai SADE on 1–6 (koodi 98 ei kelpaa). Lunta on myös silloin, kun olomuoto on 7 tai puuttuu ja SADE on 4–6.
   - Yöt 12.10.–7.12. laskettiin uudelleen. Urakkaöitä, joiden päälaji on lumi: 609 → 717; märkä tie: 455 → 358; kuura: 1 689 → 1 679.
   - Riski muuttui yhdellä urakkayöllä (13.11. PR00054056: riskiyö, suolaus ennakoiva) ja ajoitusluokka yhdellä (3.11. urakka 857: nopea → myöhäinen).
   - Yksittäisinä mittauksina 7.–8.12. Vantaan seudun urakoiden asemilla: märkä 1 914 → 1 711, lumi 995 → 1 203.
   - Vantaan yöt eivät muuttuneet: 7.12. riskiyö, laji kuura, alin tie −1,6 °C.
3. **Koko Suomen vertailun viimeisin yö** (data/suomi.json) tallennettiin ennen pistemäisen suolauksen merkintää. Nyt merkintä on mukana (79 urakkaa).
4. **Koko Suomen vertailun anturiviat:**
   - Jos asemalla oli jo tienpintavika, viallinen kitka-anturi jäi käyttöön. Nyt kitka-anturin vika merkitään erikseen.
   - Jumiutuneen kitka-anturin jakso (B) ei enää ole yön pienin kitka. Pienin kitka muuttui 22 urakkayöllä.
   - Klo 18 ja 22 tilasta jätetään pois mahdoton tai muista selvästi poikkeava tienpinta. Esimerkiksi 3.11. urakassa PR00054026 oli −60 °C, nyt −2,8 °C. Muuttui 114 urakkayöllä.
5. **Päivystyskirja: Pirkkola 1034** näkyi viallisena ("ei tienpintatietoa, keli-anturi vikana"), koska arkistossa ei ole kaistan 3 lukemaa. Nyt tienpinta tulee kelisivun keruusta samalta kaistalta kuin kelisivulla (ka1). Pirkkolan keli ei edelleenkään tee yöstä "anturi liukas" -yötä (säännöissä Pirkkolan keli on rajattu pois), joten riskiyöt eivät muuttuneet.
6. **Päivystyskirjan Digitraffic-ennustekäyrät klo 18 ja 22** alkoivat joskus edellisestä ajosta (7.12. klo 17.35). Nyt käytetään ensimmäistä ajoa klo 18.00–18.30 (ja 22.00–22.30), ja vasta jos sellaista ei ole, lähintä ajoa.
7. **Jälkitarkistus (retro.mjs):** kommentin sisään jäänyt varoituslaskenta poistettiin. Tulokset eivät muuttuneet, koska varoitus oli jo valmiiksi tyhjä.
8. **Työnkulut:**
   - Päivystyskirjan yöpaketti ja suolamerkintä käsittelevät käsin annetut tiedot (yö, tie, määrä, kirjaaja) turvallisesti. Yön päivämäärän pitää olla muotoa VVVV-KK-PP.
   - Keruun varakeruu ohitetaan vain, jos ajastimen ajo on käynnissä, jonossa tai onnistunut. Epäonnistunut ajo ei enää estä varakeruuta.
   - Tallennuksen uusintayritys siivoaa keskeytyneen yhdistämisen ennen seuraavaa yritystä.
   - RoadSurf-työnkulkuun ei koskettu (odottaa kierrosta 3b).
9. **Päivystyskirja:** jos yötä vaihtaa, kun Claude vielä täyttää kuittausta, kirjoittaa yhteenvetoa tai arvioi kuvaa, vastaus menee nyt oikealle yölle eikä auki olevalle yölle.
10. **Tekstien suojaus:** heittomerkki suojataan nyt Päivystyskirjassa. Lisäksi muutama kohta suojattiin (kelisivun Liukkausriski-ruutu, Päivystyskirjan tasomerkit, kuvat, aikajanat ja aukkovahti).
11. **Kelisivu:**
    - Salon (ja muiden urakoiden) sivu ei enää näytä Vantaan illan joukkoarviota.
    - Ydintiedot-lähde (tienpinta, kastepiste, keli, kitka) näkyy lähderivillä.
    - Viime yö -kohta näyttää jäännössuolan myös silloin, kun olosuhde ei toteutunut millään asemalla.
    - Kelauksessa tienpinnan tilasta johdettu keli näytetään oikein, eikä valittu asema enää vaihdu itsestään hetkellä, jolta lukema puuttuu.
    - Liukkausindeksin perusteluissa näkyy osa "lunta tai jäätä anturilla, kitka vielä hyvä" (30), kun se nostaa indeksiä.
    - Toimenpidelista päivittyy keruun kuurakertymän tultua samoista sarjoista kuin liukkausruudukko (ennen hetken edellisistä).
12. **Päivystyskirja:** jos Digitrafficin toteumahaku epäonnistuu, koko Suomen vertailun Vantaan rivin suolaustietoja ei enää nollata.
13. **Tuloskortin opittu tielämpö** (vertailu, ei vaikuta ennusteeseen) ei käytä epäuskottavia tienpintoja eikä Keimolan rajattua anturia.

**Päätettäväksi (Samuli), ei muutettu**

- **Päivystyskirjan joukon arvio ja Vuosaari:** arvion lähtöarvot (indeksi ja alin tienpinta klo 18 / 22) ottavat yhä mukaan Vuosaaren aseman 1071. Ilman sitä alin tienpinta muuttuu 19 päätöshetkessä 58 yöstä ja taulukon solu 9:ssä (esim. 7.12. klo 22: tie −0,5 → +1,0 °C, solu "−2…0" → "0…+2"). Näkyy vain Päivystyskirjassa.
- **Puhelinviestin kitka-anturin ristiriitamuisti (N.fx):** jos toinen kitka-anturi lakkaa mittaamasta ristiriidan aikana, ristiriita jää voimaan, kunnes molemmat taas mittaavat. Silloin aseman liukas-viesti voi estyä pitkäksi aikaa. Korjaus: sama 60 min raja kuin totuuden laskennassa. Marras–joulukuun aineistossa tapauksia on 0, mutta korjaus vaikuttaa puhelinviestiin.
- **Varjokomento klo 14–18:** laskenta käyttää 14 tunnin säätietoja, joten esimerkiksi klo 14 komento ei näe klo 03–08 eikä klo 18 komento klo 07–08. Toimenpidetaso ei muutu (yli 12 h päässä olevat tunnit eivät sitä nosta), mutta seurantataso, huippuindeksi ja alin tienpinta voivat. Korjaus: säätiedot komennon loppuun (klo 08) asti.
- **Vanhojen öiden D-totuus (tosiD):** kun kuittaus tulee jälkikäteen, yön S′-totuus päivittyy, mutta rinnalla pidettävä D-totuus ei. Korjaus päivittäisi D-totuuden samalla. Vaikuttaa vain Coworkin varjoarvioihin.

**Testit**

- Totuus-, sääntö- (v25, 1 512 tapausta ennallaan), tilanne-, ilmoitus-, suola- ja tm-testit: ok.
- Näkymätesti: 34 näkymää ok. Tekstien suojaustesti: 0 kohtaa.
- Päivystyskirja: paketit 29.11. ja 7.12., julkaisu ja skripti ok. Tulostaulun asemataulukko toimii kuittaamattomalla yöllä.
- Tiesää-arkisto: suomi.py laskettiin uudelleen 12.10.–7.12. Jälkitarkistuksen tulokset ennallaan.

**Palautus**

- Kelisivu ja Päivystyskirja: revertoi kt4-commit laskentasäilöstä.
- Työnkulut: revertoi kt4-commit tästä säilöstä.
- Tiesää-arkisto: revertoi commit 5e5a4c29 ja aja `python3 suomi.py --alku 2026-10-12 --loppu 2026-12-07`.

## 8.12.2026: Kooditarkastuksen korjaukset (kt1)
Coworkin kooditarkastus 8.12. Säännöt, indeksi, hälytykset ja puhelin pysyvät ennallaan.

**Korjattu**

1. **Viikkotaulukon "Oma ennuste: ajoissa / ohi / turhat h"** näytti 0 / 0 / 0 kaikilla viikoilla.
   - Syy: totuuden D-muutoksessa (1.12.) laskurivi jäi vahingossa kommentin sisään.
   - Nyt luvut lasketaan taas, ja totuutena on S′. Esimerkiksi viikko 48: ajoissa 6, ohi 10, turhia hälytystunteja 152.
   - Taulukko päivittyy seuraavassa tunnin keruussa.
2. **Koko Suomen yövertailu (Tiesää-arkisto suomi.py): lumisade.**
   - Ohjelma etsi olomuotokoodeja 3–6, mutta Digitraffic käyttää koodeja 7–19. Siksi lumiyöt kirjautuivat märäksi tieksi.
   - Nyt lumi tunnistetaan Digitrafficin selitteiden mukaan: lumisade 11, märkä räntä 12, räntä 13, jääkiteet 15, lumijyväset 16 ja lumirakeet 17.
   - Yöt 12.10.–7.12. laskettiin uudelleen. Lumi esiintyy nyt 609 urakkayönä (ennen 0), ja märkä tie väheni 1 080:stä 455:een. Riski muuttui 27 urakkayöllä.
   - Kelisivu ja indeksi eivät käytä tätä koodia. Ne tunnistavat lumen sadekoodista 4–6 (lumi/räntä), mikä on oikein, joten indeksi ei muutu.
3. **Vuosaaren asemat (1071, 1073) pois koko Suomen vertailusta ja joukosta.**
   - Ne poistettiin kaikesta muusta jo 28.11. (po2), mutta koko Suomen vertailussa ne olivat yhä Vantaan urakassa.
   - Vantaan rivin alin tienpinta tuli usein Vuosaaresta. Esimerkiksi 25.11. lukema muuttui −4,3:sta −3,7 °C:een ja 7.12. −2,3:sta −1,6 °C:een.
4. **Jälkitarkistuksen kuuratalukko** (Tiesää-arkisto retro, kelisivun Selvitys).
   - Sarake "Kuuraava tilanne (varoitus)" poistettiin, koska se oli aina 0.
   - Kelisivulle tulivat tilalle kitkasarakkeet: tunnit, joilla asemalla on kitkamittaus, ja niistä liukkaat.
5. **Kuurapistemallin (km) ennustetta ei enää haeta keruussa.** Malli lopetettiin 8.12.
6. **Päivystyskirjan yhteenveto (yht) sisältää taas yön puhelinilmoitusten määrän** (kenttä ilmoitukset).
   - Kenttä oli jäänyt vahingossa kommentin sisään. Ilmoitukset itse ovat yöpaketissa (notify).
7. **Toimenpidetekstin aseman nimi** (Digitraffic ennustaa liukasta kuivalle tielle) näytetään nyt turvallisesti tekstinä.

**Tarkistettu, ei vikaa**

- **Klo 18 päätös:** Päivystyskirja käyttää sivun ja varjokomennon tallennuksia, jotka tehdään vasta klo 18–19 Suomen aikaa. Klo 17.47 ajoa ei käytetä. Tarkistin kaikki 152 varjokomennon ja sivun tallennusaikaa, eikä yksikään ollut ennen klo 18:aa.
- **Pirkkola 1034:** asemalla on vain kaista 3, joten keruu käyttää sitä varakaistana. Tämä on ka1-säännön mukaista.
- **innerHTML ilman esc():iä:**
  - Testasin sivun datalla, jonka kaikkiin teksteihin lisättiin HTML-merkki. Merkki päätyi sivulle vain yhdessä kohdassa (kohta 7, korjattu).
  - Muut kohdat suojataan myöhemmin, kun teksti viedään sivulle.

**Testit**

- Uusi tarkistus viikkotaulukolle; totuustestit ok.
- Sääntötesti: v25 kaikki 1 512 tapausta ennallaan.
- Tilanne-, ilmoitus-, suola- ja tm-testit: ok.
- Näkymätesti: 34 näkymää ok.
- Päivystyskirjan paketti ja skripti: ok.

**Muistiin keväälle:** Päivystyskirjan paketin ajastus (kirja.yml, 25 6 * * *) on UTC-aikaa. Kesäaikaan siirryttäessä 28.3.2027 paketti valmistuu klo 9.25 eikä klo 8.25. Ajastus on siirrettävä tuntia aiemmaksi (25 5 * * *).

**Palautus**

- Kelisivu ja Päivystyskirja: revertoi kt1-commit laskentasäilöstä.
- Tiesää-arkisto: revertoi commit 69d158c7 (suomi.py ja retro.mjs) ja aja `python3 suomi.py --alku 2026-10-12 --loppu 2026-12-07`, jolloin yöt lasketaan uudelleen vanhalla tavalla.

## 8.12.2026: Kuurapistemalli km pois Päivystyskirjan Seurannasta (km2)
Samulin päätös 8.12. (kierros 3b): kuurapistemalli km on lopetettu. Cowork poisti km:n opetuksen ja ennusteen Tiesää-arkistosta (commitit 13e6c44 ja 6a5c3c8). Tiedosto km/verif.json jää arkistoon, mutta se ei enää päivity.

**Mitä muuttui**
- Päivystyskirjan Seurannasta poistui kortti "Kuurapistemalli (varjo, km1)".
- Yöpaketti ei enää hae km/verif.json-tiedostoa Tiesää-arkistosta (Päivystyskirjan yöpaketti -työnkulku), eikä Seurannan paketissa ole enää kenttää `kmv`.
- Sivu, indeksi, hälytykset ja puhelin pysyvät ennallaan.
- Aamuajon kehotteessa ei mainita km:ää, joten kehote ei muutu. Coworkin ajastettua tehtävää ei tarvitse päivittää.
- Vanhojen öiden varjokomennon km-tasot jäävät aamuvertailun historiaan.
- Keruu jättää km:n varjon pois itsestään, kun km/latest.json vanhenee. Tähän ei tehty muutosta.
- Muutos näkyy Päivystyskirjassa, kun se julkaistaan seuraavan kerran (kirja/julkaise.py).

**Testit**
- Yöpaketti koottiin yöltä 29.11. ilman verkkoa. Seurannassa ovat learn, osuma, retro, rsv, scorecard ja tmv, mutta ei kmv.
- Päivystyskirjan skriptin syntaksi tarkistettiin: ok.

**Palautus:** revertoi tämän muutoksen commitit molemmista säilöistä. Kortti näyttää silloin km/verif.json-tiedoston viimeisen, jo päättyneen tilan.

## 8.12.2026: Yön totuus S′ käyttöön (st4)
Samulin päätös 8.12.: st3c2:n muunnelma S′ ja vastaus kysymykseen 1. Tämä ei ole sääntömuutos. Indeksi (v25), sivun ennuste ja puhelin pysyvät ennallaan, vain arvio muuttuu. Periaate on, että suolaus voi pelastaa ennusteen mutta ei kaataa sitä.

**Mitä muuttui**

- **Jäännössuola (S1′).** Kuura ja märkä tie pakkasella eivät enää ole asemalla olosuhde, jos kolme ehtoa täyttyy:
  - tie oli suolattu klo 18 (anturi tai Harjan suolaus aseman kohdalla);
  - suolaus tehtiin ennen illan ensimmäistä hälytystä (aseman indeksi ≥ 50 yön ennusteessa tai sivun toimenpide klo 18 tai 22);
  - liukasta ei mitattu.
  - Hälytyksen jälkeen tehty ennakkosuolaus ei poista olosuhdetta.
- **Suolaus vain korottaa (S2′), sivu.** Yö on aiheellinen, jos kolme ehtoa täyttyy:
  - urakka suolasi ennen ensimmäistä olosuhdetta;
  - liukasta ei mitattu;
  - klo 18 tai 22 tallennus ennen olosuhdetta oli toimenpide.
  - Indeksin arvio tehdään kuten ennen, S′-olosuhteella.
- **Kysymys 1.** Sivun tallennus lasketaan olosuhdetta edeltäväksi myös silloin, kun olosuhde näkyy ensimmäisen kerran samassa ajossa. Tämän vuoksi 29.11. on aiheellinen.
- **Mitattu liukas ja lumi/jää anturilla** lasketaan aina.

**Missä S′ näkyy**

- Yötiedostot (data/nights) ja Viime yö -kortti. Viime yö näyttää, monellako asemalla kuura tai märkä jäi jäännössuolan vuoksi laskematta.
- Varjokomennon ja Päivystyskirjan aamuvertailu.
- Sivun aamuvertailu (data/sivupaatos.json).
- Tunniste on tv = DS.

**D jää rinnalle Coworkin varjoarvioita varten:**

| Tiedosto | D:n kentät |
|---|---|
| Yötiedostot | `needD`, `needTD`, `needAllD`, `leadD`, `summaryD` |
| Varjokomennon arvio | `tosiD` |
| Sivupaatos | `resD`, `needD`, `firstNeedD` |
| Päivystyskirjan yht-paketti | `oloD`, `oloStD` |

**Vanhat yöt lasketaan kerran uudelleen**

- Kaikki valmiit yöt, joille havaintorivejä on vielä tallessa, ja varjokomennon vertailut lasketaan uudelleen (merkintä DS1).
- Sivun aamuvertailut 3.11.–7.12. lasketaan uudelleen S′:lla, ja D-korjaus tulee samalla mukaan.
- Sivun klo 18 ja 22 tallennusajat vanhoille öille ovat uudessa tiedostossa data/sivupaatos-klo.json. Ne ovat git-historiasta 11.11. alkaen. Sitä ennen aika on slotin tasatunti, koska tarkkaa aikaa ei ole.
- Uudet yöt tallentavat ajat itse.

**Sivun aamuvertailun muutokset**

| Yö | Ennen | Nyt (S′) | D | Syy |
|---|---|---|---|---|
| 5.11. | aiheellinen | turha | turha | D-korjaus |
| 13.11. | aiheellinen | turha | turha | D-korjaus |
| 24.11. | ohi | oikein | oikein | D-korjaus (Vuosaari pois) |
| 25.11. | ohi | oikein | oikein | D-korjaus (Vuosaari pois) |
| 29.11. | ohi | aiheellinen | ohi | Kysymys 1: urakka suolasi klo 18.05. Olosuhde näkyi klo 18.17.22, ja klo 18 toimenpide tallentui samasta ajosta klo 18.17.56. |
| 6.12. | ohi | aiheellinen | ohi | S2′: urakka suolasi klo 18.20, olosuhde alkoi klo 05.47, ja klo 18 taso oli toimenpide. |

Yhteensä (oikein / aiheellinen / ohi / turha):
- D: 18 / 10 / 5 / 2.
- S′: 18 / 12 / 3 / 2.

**Asemat ja varjokomento**

- S1′ poistaa olosuhteen 14 asemayöltä. Ne ovat samat kuin st3c2:ssa.
- Päivystyskirjan aamuvertailussa yhdenkään yön totuus ei muutu, koska kuittaukset ratkaisevat. Olosuhdeasemien määrät muuttuvat 8.11., 14.11., 22.11., 28.11., 29.11., 6.12. ja 7.12.

**Coworkille**

- Aamuajon kehote ei muutu, joten ajastettua tehtävää ei tarvitse päivittää.
- Varjoarviot (tm_varjo, om_varjo) voi ajaa kummallakin totuudella:
  - S′: `need`, `needT`, `needAll`;
  - D: `needD`, `needTD`, `needAllD`.
- Päivystyskirjan selitetekstit (Tulostaulu ja asemien selite) mainitsevat nyt jäännössuolan. Ne näkyvät, kun Päivystyskirja julkaistaan seuraavan kerran (kirja/julkaise.py).

**Testit**

- Uusi testi totuus.test.mjs: 20 tarkistusta, kaikki ok.
- Sääntötesti: v25 kaikki 1 512 tapausta ennallaan.
- Tilanne-, ilmoitus-, suola- ja tm-testit: ok.
- Näkymätesti: 34 näkymää ok (Viime yö S′-datalla).
- pd1 ajettiin paikallisesti datan kopiolla: 35 yötä laskettiin uudelleen, ja toinen ajo ei muuttanut mitään.
- Vertailu st3c2:een on laskentasäilössä: testit/ehdotukset/st4/tulos.txt.

**Palautus**

- Revertoi tämän muutoksen yhdistetyt commitit molemmista säilöistä.
- Yötiedostot ja varjokomennon vertailut palautuvat D:hen itsestään seuraavassa keruussa. Niiden merkintä DS1 ei vastaa palautetun koodin merkintää D1, joten ne lasketaan kerran uudelleen.
- Sivupaatos.json:n historiaan jää S′-tulos. Jos haluat siihen D:n, kopioi historian riveillä `resD` kenttään `res`. D-korjaus (5.11., 13.11., 24.–25.11.) säilyy silloin.
- data/sivupaatos-klo.json on harmiton, ja sen voi poistaa.

## 8.12.2026: Totuustesti st3c2: tarkennettu muunnelma S′ (ei sääntö- eikä totuusmuutosta)
st3c:n jatko Samulin vastausten (8.12.) pohjalta. Periaate: suolaus voi pelastaa ennusteen, mutta ei kaataa sitä. Säännöt (v25), totuus (D), sivu, puhelin ja tallennetut arviot pysyvät ennallaan.

Raportti on laskentasäilössä: testit/ehdotukset/st3c2-totuustesti.md.

**Muunnelma S′**

- **Jäännössuola (S1′).** Kuura ja märkä tie pakkasella jätetään pois asemalta vain, jos tie oli suolattu klo 18 jo ennen illan ensimmäistä hälytystä eikä liukasta mitattu.
  - Hälytys tarkoittaa, että aseman indeksi oli ≥ 50 tai sivulla oli toimenpide.
  - Hälytyksen jälkeen tehty ennakkosuolaus ei poista olosuhdetta.
- **Suolaus vain korottaa (S2′).**
  - Sivu: jos urakka suolasi ennen olosuhdetta ja klo 18 tai 22 taso oli ennen olosuhdetta toimenpide, yö on aiheellinen. Muuten yö arvioidaan kuten ennenkin.
  - Indeksi: arvio ei muutu.
- **S3:** mitattu liukas ja lumi/jää lasketaan aina.

**Sivun yöarvio** (oikein / aiheellinen / ohi / turha, yöt 3.11.–7.12.)

| Totuus | Tulos |
|---|---|
| D | 18 / 10 / 5 / 2 |
| S (st3c) | 18 / 10 / 5 / 2 |
| S′ | 18 / 11 / 4 / 2 |

- **6.12. ohi → aiheellinen.** Brobölentiellä oli jäännössuolaa, urakka suolasi klo 18.20, ja klo 18 taso oli toimenpide.
- **26.11. ja 7.12.** pysyvät aiheellisina. st3c:ssä ne laskivat ohiksi.
- **29.11. jää ohiksi 34 sekunnin erolla.** Olosuhde näkyi illan ensimmäisellä mittauksella klo 18.17.22, ja sivun klo 18 toimenpide tallentui samasta ajosta klo 18.17.56.

**Indeksi v25** (osui / turha / ohi, 11 asemaa)

| Ennuste | D | S′ |
|---|---|---|
| +6 h | 46 / 42 / 28 | 43 / 45 / 17 |
| +12 h | 54 / 67 / 20 | 49 / 72 / 11 |

- Öiden luokat eivät muutu.
- 14 asemayötä muuttuu, ja kaikki muutokset ovat jäännössuolaa. Esimerkiksi 7.12. Jakomäki ja Brobölentie siirtyvät ohista oikeiksi.
- Osumista turhiksi siirtyvät 22.11. Jakomäki ja Porttipuisto sekä 6.12. Brobölentie, +12 h:lla lisäksi 14.11. Sipoonlahti ja 28.11. Brobölentie.
- 21.11. Pirkkola, Keimola ja Vantaankoski sekä 22.11. Brobölentie pysyvät osumina.
- st3c:n alennukset 14.11. Kytömaassa ja 3.12. neljällä asemalla poistuvat.

**Coworkille, päätettävää (Samuli)**

1. **29.11.:** lasketaanko sivun klo 18 tallennus olosuhdetta edeltäväksi, kun olosuhde näkyy vasta samassa illan ensimmäisessä ajossa? Jos lasketaan, 29.11. on aiheellinen ja sivun tulos on 18 / 12 / 3 / 2.
2. **Otetaanko S′ käyttöön kierroksella 3b?** Sen jälkeen sivupaatos-historia korjataan.

**Testi:** sama aineisto ja jälkiajo kuin st3c:ssä. Skripti toistaa tulostiedoston.

**Perutaan:** tuotantoon ei tehty muutoksia. Laskentasäilöstä voi poistaa st3c2-tiedostot.

## 8.12.2026: Ajoapuri poistettu (aa1)
Samulin pyynnöstä. Ajoapuri-sivu (`ajoapuri.html`) poistettiin tästä säilöstä ja laskentasäilöstä. Sivun kopiot olivat identtiset, eikä mikään sivu, ajo tai skripti linkittänyt niihin. Osoite sambbor.github.io/Vantaakeli/ajoapuri.html lakkaa toimimasta seuraavassa julkaisussa.

**Perutaan:** palautetaan aa1-commitit tässä säilössä ja laskentasäilössä.

## 8.12.2026: Totuustesti st3c: suolattu tie arviossa (ei sääntö- eikä totuusmuutosta)
Kierroksen 3b koe Samulin pyynnöstä 8.12. Säännöt (v25), totuus (D), sivu, puhelin ja tallennetut arviot pysyvät ennallaan.

Kokeiltu totuusmuunnelma S koskee vain arviota. Raportti ja skriptit ovat laskentasäilössä: testit/ehdotukset/st3c-totuustesti.md ja kansio st3c/.

**Mitä testattiin**

Kun urakka suolaa ajoissa, sivu siirtyy oikein tasolle "tie on suolattu – seuraa". Silti nykyinen totuus D laskee kuuran tai märän tien pakkasella olosuhteeksi, ja arvio tekee yöstä ohin. Muunnelma S:

- **S1.** Kuura ja märkä tie pakkasella eivät ole olosuhde asemalla, jossa tie oli suolattu jo klo 18, ellei asemalla mitattu liukasta.
  - Suolattu tarkoittaa samaa kuin indeksissä: jäätymispisteanturi ≤ −1 °C tai Harjan suolaus voimassa.
- **S2.** Jos urakka suolasi yöllä ennen olosuhteen alkua eikä liukasta mitattu, arvio tehdään suolausta edeltävän tilanteen mukaan.
  - Sivu: klo 18 taso. Toimenpide → aiheellinen, muuten ohi.
  - Indeksi: vain ennen aseman suolausta tehdyt ennusteet. Hälytys → osui, muuten ohi.
- **S3.** Mitattu liukas ja lumi/jää anturilla lasketaan aina.

**Aineisto**

- Jakso: yöt 2.–3.11. … 7.–8.12.
- Asemayöt, joilla on olosuhde: D 83, S 65.
- Indeksi: nykyiset säännöt v25 ajettiin jälkikäteen 11 asemalle (9 679 laskentaa).
- Pirkkola puuttuu jälkiajosta. Se arvioitiin sivun omista ennusteista (säännöt v25 vasta 1.12. alkaen).

**Sivun yöarvio** (oikein / aiheellinen / ohi / turha, yöt 3.11.–7.12.)

| Totuus | Tulos |
|---|---|
| Tallennettu | 16 / 12 / 7 / 0 |
| D | 18 / 10 / 5 / 2 |
| S | 18 / 10 / 5 / 2 |

Muuttuneet yöt D → S:

- **6.12. ohi → aiheellinen.** Brobölentie oli suolattu klo 18. Urakka suolasi klo 18.20, ja sivu oli klo 18.18 tasolla toimenpide.
- **29.11. ohi → aiheellinen.** Urakka suolasi klo 18.05, ennen ensimmäistä olosuhdetta klo 18.17. Klo 18 taso oli toimenpide.
- **26.11. aiheellinen → ohi.** Urakka suolasi klo 02.08. Klo 18 taso oli seuranta, vaikka klo 22 toimenpide oli jo ennen suolausta.
- **7.12. aiheellinen → ohi.** Jakomäki ja Brobölentie olivat suolattuja klo 18, joten jäljelle jäi Pirkkola. Urakka suolasi klo 21.31, ja klo 18 taso oli seuranta.

Jos S2 vain korottaa eikä laske aiheellista ohiksi, tulos on 18 / 12 / 3 / 2.

**Indeksi v25** (osui / turha / ohi, 11 asemaa)

| Ennuste | D | S |
|---|---|---|
| +6 h | 46 / 42 / 28 | 35 / 48 / 22 |
| +12 h | 54 / 67 / 20 | 46 / 75 / 11 |

- Öiden luokat eivät muutu kummallakaan ennusteella. +6 h: 14 osui, 5 turhaa, 1 ohi; +12 h: 14 osui, 8 turhaa, 1 ohi.
- 23 asemayötä muuttuu:
  - suolatulla tiellä ohi → oikein (esimerkiksi 7.12. Jakomäki ja Brobölentie);
  - osui → turha, kun tie oli suolattu jo klo 18 (pääosin 21.11., 22.11. ja 6.12.);
  - +6 h osui → ohi, kun hälytys tuli vasta aseman suolauksen jälkeen (14.11. Kytömaa ja 3.12. neljä asemaa).
- Taulukko asemineen, suolausaikoineen ja pienimpine kitkoineen on raportissa.

**Miksi sivun historiassa 24.11. ja 25.11. ovat ohi**

Sivun arvio tehdään kerran, yötä seuraavana aamuna, eikä sitä lasketa myöhemmin uudelleen.

- Arviohetkellä yötiedostossa oli mitattu liukas vanhalla totuudella (anturin kelikoodi):
  - 24.11.: Vuosaari;
  - 25.11.: Vuosaari ja Itäsalmi.
- Vuosaari poistettiin urakan asemista 28.11.
- D (1.12.) lukee mitatun liukkaan vain kitkasta. Itäsalmen kitka oli koko yön 0,82.

Historia on laskettu uudelleen D:llä (st3c/sivupaatos-historia-D.json). Neljä luokkaa muuttuu:

- 5.11. ja 13.11.: aiheellinen → turha;
- 24.11. ja 25.11.: ohi → oikein.

Tämän sivun `data/sivupaatos.json` on ennallaan. Historian korjaus tänne on erillinen muutos, jos niin päätetään.

**Coworkille, päätettävää (Samuli)**

1. **S2 ja klo 18 taso.** Klo 18 tason käyttö laskee 26.11. ja 7.12. aiheellisesta ohiksi. Vaihtoehdot:
   - S2 vain korottaa;
   - käytetään viimeisintä suolausta edeltävää tallennusta. Silloin 26.11. pysyy aiheellisena.
2. **S1 ja ennakkosuolaus.** S1 tekee osumasta turhan myös silloin, kun suolaus tehtiin iltapäivällä ennusteen hälytyksen jälkeen: 21.11. Keimola, Vantaankoski ja Pirkkola sekä 22.11. Brobölentie. Rajataanko S1 suolauksiin, jotka tehtiin ennen illan ensimmäistä hälytystä?
3. **S2 asema vai urakka.** S2 kannattaa katsoa aseman kohdalta (Harja 500 m), ei urakan ensimmäisestä suolauksesta. Urakan ensimmäinen suolaus on usein muualla tunteja aiemmin, ja silloin +6 h:n osumat putoavat 35:stä 28:aan.

**Testi**

- D:n uudelleenlasku täsmää tallennettuihin yötiedostoihin kaikissa 428 asemayössä.
- Indeksin jälkiajo on päällekkäiseltä jaksolta identtinen st3b:n ajon kanssa (7 957 laskentaa).
- Skriptit toistavat tulostiedostot.
- Tiesää-arkistoon ei jäänyt muutoksia.

**Perutaan:** tuotantoon ei tehty muutoksia. Laskentasäilöstä voi poistaa testit/ehdotukset/st3c-totuustesti.md ja kansion st3c/, tai st3c-commitin voi revertoida.

## 6.12.2026: Käyttämätöntä koodia poistettu (ko1, ei toiminnallista muutosta)
Koodin tarkastuksesta 6.12. Laskentaan, sääntöihin, sivujen ulkoasuun ja ilmoituksiin ei koskettu.

- **Laskentasivu:**
  - Vanhan Seuranta-näkymän piirtokoodi poistettiin. Näkymä ("Osuiko sivu?" ja oman tienpintamallin varjo) siirtyi Päivystyskirjaan 9.11., mutta koodi jäi sivulle.
  - Muita funktioita ja muuttujia, joita mikään ei käyttänyt, poistettiin. Yhteensä poistui noin 170 riviä.
  - Julkinen sivu keveni hieman (311 → 310 kt).
- **Pienet poistot muualla:**
  - keruu (collect.mjs);
  - Päivystyskirjan pohja (tulee mukaan seuraavassa julkaisussa);
  - Koko Suomen sivu ja Heinolan sivu;
  - laskennan ja Tiesää-arkiston Python-skriptit.
- **Ennallaan:** ajoapurin `watchId` ja `wake`. Ne näyttivät käyttämättömiltä, mutta ne pitävät näytön päällä ja sijainnin seurannan käynnissä. Selvitys 6.12. listasi ne virheellisesti.
- **Coworkille:** `tm_varjo.py`:n rivillä 268 muuttuja `res` lasketaan, mutta sitä ei käytetä. Tiedostoon ei koskettu.
- **Testi:**
  - Laskentasivun pohdinta on tallennetulla datalla kaikilla urakoilla (Vantaa, Salo, Herttoniemi) klo 15 ja klo 23 merkki merkiltä sama kuin ennen siivousta, eikä sivuvirheitä ole.
  - Näkymätesti (34 näkymää, tietokone ja puhelin) meni läpi.
  - Sääntötesti (1 512 tapausta) sekä tilanne-, ilmoitus-, suola- ja tm-testit menivät läpi.
  - Koko Suomen ja Heinolan sivut toimivat tietokoneella ja puhelimella ilman virheitä.
  - Tiesää-arkiston ennustevertailu on sama ennen ja jälkeen.
- **Perutaan:** palautetaan ko1-commitit:
  - laskentasäilössä;
  - tässä säilössä (`suomi/index.html` ja `heinola/index.html`);
  - Tiesää-arkistossa (32f8ee0e).

## 6.12.2026: Sivun julkaisu yritetään tarvittaessa toisen kerran (jv1, ei sääntömuutos)
- **Ongelma:**
  - Keliaineiston keruu epäonnistui noin 6 ajossa sadasta vaiheessa "Julkaise sivu". GitHub Pages vastasi "Deployment failed, try again later", eli vika oli GitHubin päässä.
  - Aineisto tallentui normaalisti, mutta sivu jäi edelliseen versioon seuraavaan ajoon asti (noin 10 min).
  - Punaiset ajot peittivät oikeat viat.
- **Nyt:**
  - Jos julkaisu epäonnistuu, sama sivu julkaistaan uudelleen 30 s kuluttua.
  - Ajo merkitään epäonnistuneeksi vasta, jos toinenkin yritys epäonnistuu.
  - Ensimmäisen yrityksen virhe näkyy ajon yhteenvedossa varoituksena "Sivun julkaisu epäonnistui ensimmäisellä yrityksellä".
- **Node 20 -varoitus:** ajolokin mukaan GitHub ajaa vanhat julkaisutoiminnot jo Node 24:llä, ja ne toimivat. Päivitystä ei nyt tarvita. Tämä korjaa 6.12. selvityksen arvion.
- **Testi:**
  - Työnkulku tarkistettiin actionlintillä, eikä huomautuksia tullut.
  - Varsinainen vaikutus näkyy ajoista yhdistämisen jälkeen: epäonnistuneita keruita pitäisi olla selvästi alle 6 sadasta.
- **Perutaan:** palautetaan tämän säilön jv1-commit (`.github/workflows/keli-data.yml`).

## 6.12.2026: Puhelinilmoitus ei enää katoa, jos lähetys epäonnistuu (il1, ei sääntömuutos)
Vika löytyi koodin tarkastuksessa 6.12. Sääntöihin (v25) ja ilmoitusten määrään ei koskettu.

- **Ennen:**
  - Keruu merkitsi päivän ilmoituksen lähetetyksi jo ennen kuin se lähetettiin.
  - Jos ilmoituspalvelu (ntfy) ei vastannut, esimerkiksi aikakatkaisun tai katkon takia, päivän "Liukkausriski" tai "Asema mittaa liukasta" jäi kokonaan tulematta. Sitä ei yritetty uudelleen.
  - Sama koski kenttävahdin "puuttuu"- ja "palasi"-ilmoituksia.
- **Nyt:**
  - Ilmoitus merkitään lähetetyksi vasta, kun ntfy on ottanut sen vastaan.
  - Epäonnistunut ilmoitus yritetään uudelleen seuraavalla täydellä keruuajolla (noin 30 min päästä), jos tilanne jatkuu.
  - Lokiin tulee rivi "Ilmoitus jäi lähettämättä (…), yritetään seuraavalla ajolla".
- **Ennallaan:**
  - Vuorokaudessa (klo 18–18) lähtee enintään yksi "Liukkausriski" ja yksi "Asema mittaa liukasta".
  - Mitattu liukas ilmoitetaan vasta kahdesta peräkkäisestä lukemasta.
  - Hiljaiset tunnit (klo 22–06) ovat ennallaan.
- **Harvinainen sivuvaikutus:** jos ntfy ottaa viestin vastaan mutta sen vastaus katoaa matkalla, sama viesti voi tulla kahdesti. Tätä pidetään parempana kuin kokonaan puuttuvaa viestiä.
- **Testi:** uusi testi `testit/ilmoitus.test.mjs` (18 tarkistusta) ajetaan laskentasäilön Testit-työnkulussa. Testi kokeilee:
  - epäonnistuneen lähetyksen (palvelu alhaalla, yhteysvirhe, hylätty pyyntö);
  - uusintaa seuraavalla ajolla;
  - kahta viestiä samassa ajossa, joista toinen epäonnistuu;
  - kenttävahtia.

  Ilman korjausta testissä on 11 virhettä. Sääntötesti (1 512 tapausta) on ennallaan.
- **Perutaan:** laskentasäilössä palautetaan il1-commit (collect.mjs, testi ja Testit-työnkulun rivi).

## 6.12.2026: Päätöslaatikko näyttää riskialttiimmat tiet ja pieniä korjauksia (db2, ei sääntömuutos)
Samulin pyytämä läpikäynti 6.12. Laskentaan ja sääntöihin (v25) ei koskettu.

- **Päätöslaatikon ja Liukkaudentorjunta-kortin paikka:** paikka on nyt riskialttiimmat asemat (suurin liukkausindeksi ikkunassa, sitten aikaisin riski). Ennen se oli kaksi ensimmäistä suolatonta asemaa asemalistan järjestyksessä.
  - Esimerkki 6.12. klo 17.30, Vantaa: laatikossa luki "Tie 3 Keimola, Tie 4 Jakomäki", vaikka näiden asemien indeksi oli enintään 30 ja riski 95 oli tiellä 148 Brobölentie.
  - Kortin kamerakuvat tulevat samassa järjestyksessä, eli riskialttiimpien asemien kameroista.
  - Ehdotus, taso ja aikaraja eivät muutu. sivupaatos.json ei tallenna paikkaa.
- **Miksi?-teksti ei enää ristiriidassa tason kanssa:** jos Digitrafficin syy on rajattu kuivalla tiellä (dk1), mutta kortti on silti Valmistaudu- tai Kiireellinen-tasolla, tekstissä lukee nyt, että rajaus koskee näiden teiden asemia ja kortin taso tulee urakan kylmimmän kohdan ennusteesta. Ennen tekstissä luki "Taso rajattu seurantaan".
- **Liukkausennusteen Tiekohdat-lista:** sama osuus samalla tunnilla näkyy kerran (ennen esim. "klo 05 Turku-Helsinki moottoritie 1.24 – kuura (100)" kahdesti).
- **Toimenpidetarve-otsikko latauksen aikana:** klo 14–22 otsikossa lukee heti "Klo 08 asti". Ennen latauksen ajan luki "Seuraavat 10 h".
- **Herttoniemen pohdinta ei enää tallennu säilöön:** herttoniemi/data/pohdinta.json (noin 290 kt, joka ajo) ja osuma.json menevät vain julkaisuun, kuten Vantaan ja Salon.
- **Suolatesti** (testit/suola.test.mjs) etsii Vantaakeli-kansion laskennan vierestä eikä kaadu, jos sitä ei ole.
- **Testi:** tilanne.test.mjs tarkistaa paikan järjestyksen. Sääntötesti (1 512 tapausta) ja näkymätesti (34 näkymää) menivät läpi.
- **Perutaan:** palautetaan tämän merkinnän muutokset (laskenta.html, tunnus db2, ja .gitignore).

## 6.12.2026: Sivu testataan puhelin- ja tietokonekoossa ennen julkaisua, ja kaksi puhelinnäkymää ei enää vieri sivuttain (nt1, ei sääntömuutos)
- **Näkymätesti:** kun laskentasivu muuttuu, sivu avataan ennen julkaisua kaikille urakoille (Vantaa, Salo, Herttoniemi) tietokoneen ja puhelimen koossa, ja jokainen välilehti käydään läpi.
  - Testi huomaa skriptivirheet, sivuttain vierivän sivun ja tyhjän välilehden.
  - Jos jokin näkymä ei läpäise, julkaistaan edellinen sivu ja ajoon jää varoitus. Data päivittyy silti normaalisti.
  - Sama testi ajetaan laskentasäilön muutoksille ennen kuin ne yhdistetään.
- **Korjattu puhelimella:**
  - Herttoniemen otsikko "Herttoniemen katu-urakka · keli" levensi koko sivua, joten sivu vieri sivuttain kaikilla välilehdillä. Otsikko rivittyy nyt kahdelle riville.
  - Jälkiselvityksen Vuorokausi-valinta levensi sivua Vantaalla ja Salossa. Valinta mahtuu nyt näytölle.

## 5.12.2026: Tilanne katsoo iltapäivällä aamuun asti, ja ruuduissa on "Tie alin nyt" (tl3, ei sääntömuutos)
Samulin pyyntö 5.12. Muutos koskee kaikkia urakoita (Vantaa, Salo ja Herttoniemi).

- **Ikkuna:** klo 14–22 (Suomen aika) Tilanne katsoo seuraavaan klo 08:aan asti, muulloin 10 h kuten ennen.
  - Ikkuna koskee päätöslaatikkoa, Toimenpidetarve-kortteja, ruutuja ja suolanauhaa.
  - Ikkuna näkyy otsikoissa:
    - ruuduissa "Tie alin klo 08 asti" / "Tie alin 10 h";
    - Toimenpidetarve-otsikon vieressä "Klo 08 asti – tarkista asemilta ja kameroista";
    - päätöslaatikossa "Laskettu klo 15.00 · ikkuna klo 08 asti".
  - "Myöhemmin"-rivi kertoo edelleen ikkunan jälkeisen riskin.
- **Ruutuja on neljä:**
  - Uusi ruutu **Tie alin nyt** näyttää alimman mitatun tienpinnan, aseman ja mittausajan. Värit ovat kuten ennen: ≤ 0 °C punainen ja ≤ 2 °C keltainen.
  - **Tie alin 10 h / klo 08 asti** näyttää jatkossa vain ennusteen alimman arvon (asema ja kellonaika).
  - Liukkausriski ja Sade ovat ennallaan.
  - Ruudut näkyvät myös päätöslaatikon alarivillä.
- **Yli 12 h päässä olevat tunnit ovat suuntaa-antavia.** Niille ei ole omaa tienpintamallia eikä Digitrafficin tienpintaennustetta.
  - Jos riski alkaa yli 12 h päästä, päätöslaatikko ja kortti ovat enintään seuranta-tasolla, ja korttiin tulee merkintä "suuntaa-antava".
  - Toimenpidetaso tulee, kun riski on 12 h sisällä.
  - Tuleva yö -nauhassa nämä tunnit ovat raidallisia kuten Liukkausennusteessa. Selitteessä lukee "raidallinen = suuntaa-antava, yli 12 h".
  - Liukkausriski-ruutu on keltainen, jos ikkunan riski on vain suuntaa-antavilla tunneilla.
- **Ennallaan:**
  - Puhelinilmoitukset, varjokomento ja aamuvertailu pysyvät 10 h:ssa, eikä viestejä tule lisää. Niiden koodi (collect.mjs) ja säännöt (saannot.js, v25) eivät muuttuneet.
  - sivupaatos.jsonin arvio lasketaan edelleen 10 h:n ikkunalla.
  - Uudet kentät:
    - `now.ikkuna` (sivun ikkunan pituus tunteina, esim. 17 klo 15);
    - `now.ikkunaTxt` ("klo 08 asti" / "10 h").
- **Testi:** keruun ja sivun haut tallennettiin 5.12. ja toistettiin aikasiirrettyinä jäädytetyllä kellolla klo 15 ja klo 23, jokaiselle kolmelle urakalle vanhalla ja uudella sivulla.
  - **Klo 15:** ikkuna klo 08 asti (17 h). Vantaalla seurantatason päätös pysyy, mutta korttien sisältö muuttuu:
    - kuura- ja liukkauskortit erottuvat ("Mahdollinen liukkaus – seuraa" ja "Kuura mahdollinen – kuuraaminen ei ole alkanut");
    - Salossa riskitunteja on 11 → 13.
  - **Klo 23:** ikkuna 10 h, ja kortit ovat samat kuin ennen.
  - Sivupaatos-arvio (taso, aikaraja, kortit, tienpinnan lähde) oli kaikissa kuudessa tapauksessa sama kuin ennen. Liukkausindeksin sarjat olivat samat.
  - Julkinen sivu näytti klo 15 ja 23 työpöydällä sekä puhelimella tummassa tilassa ilman sivun virheitä ja ilman vaakavieritystä. Klo 15 nauhassa oli 4 raidallista tuntia (klo 04–08).
  - Yksikkötesti (testit/tilanne.test.mjs, myös Actionsissa) tarkistaa:
    - ikkunan rajat klo 14.00 ja 22.00 sekä kesäajan;
    - yli 12 h kortin rajauksen seurantaan;
    - että 11,9 h kortti pysyy toimenpidetasolla.
  - Sääntötesti (1 512 tapausta), suolatesti ja tm-testi menivät läpi ennallaan.
- **Perutaan:** laskenta.html:ssä `tlWinCalc` palautetaan aina `{h: 10, lbl: '10 h'}`, ja computeActionsista poistetaan `tlExt`-kutsu. Ruudut saa takaisin tämän muutoksen edellisestä versiosta (renderSummary).
- **Coworkille:**
  - Tilanne-välilehden ikkuna vaihtelee nyt kellonajan mukaan. Päivystyskirjaa tai ohjeita, joissa lukee "seuraavat 10 h", voi tarkentaa: "klo 14–22 seuraavaan klo 08:aan asti".
  - sivupaatos.jsonin vertailu varjokomentoon on ennallaan 10 h:ssa. Uusi kenttä `ikkuna` kertoo, mitä sivu näytti.
  - Ruutu "Tie alin" on nyt kaksi ruutua: mitattu nyt ja ennuste.

## 4.12.2026: Herttoniemen kartalle taustakartta (kt1, ei sääntömuutos)
Samulin pyyntö 4.12. ("taitaa olla tyhjää"). Herttoniemen Tilannekartan taustalla on Helsingin kaupungin avoin Karttasarja (harmaa, WMS, kartta.hel.fi): kadut nimineen, kevyen liikenteen väylät ja rantaviiva. Lähennettäessä haetaan tarkempi kartta. Tummassa teemassa kartta näytetään käänteisvärein. Asemat, kamerat ja paikannimet piirtyvät kartan päälle kuten ennen. Vantaan ja Salon kartta ennallaan.

- **Testi:** Herttoniemi koko alue, lähennetty ja tumma teema ilman virheitä; Vantaalla ei taustakarttahakuja. Sääntö-, suola- ja tm-testit läpi.
- **Perutaan:** laskenta.html `URAKAT.herttoniemi.bg` pois.

## 4.12.2026: Herttoniemelle Toimenpidetarve, Viime yö ja Tuleva yö (ht2, ei sääntömuutos)
Samulin pyyntö 4.12. Herttoniemen Tilanne-välilehdellä ovat taas Toimenpidetarve-kortit, Tuleva yö -nauha ja Viime yö. Niistä puuttuvat Herttoniemelle kuulumattomat osat: töiden merkit (S/A/H) ja Työt-rivi, naapuriurakat ja varjokomento. Kelikatsaus jää pois. Viime yö näkyy ensimmäisen kerran 5.12. aamulla, kun Herttoniemen ensimmäinen yö (4.–5.12.) on kerätty.

- **Testi:** Vantaan ja Salon pohdinta ja sivun kaikkien välilehtien teksti samat kuin ennen ht1:tä (samat tallenteet). Herttoniemi: Viime yö piirtyy ilman virheitä.
- **Perutaan:** laskenta.html `URAKAT.herttoniemi.off` takaisin listaan `#night-line`, `#actions`, `#night` ja `loadNight`-funktion alkuun `if(U.lite) return;`.

## 4.12.2026: Uusi urakka Herttoniemi (ht1, ei sääntömuutos)
Samulin pyyntö 4.12. Kelisivulla on Helsingin kaupungin katu-urakka Herttoniemi samalla tavalla kuin Salo (ur1): sama koodi, asetus `URAKAT.herttoniemi` (laskenta.html ja collect.mjs), osoite **https://sambbor.github.io/Vantaakeli/?u=herttoniemi** (myös .../herttoniemi/), data `herttoniemi/data/`.

- **Asemat kiinteällä listalla** (Digitrafficissa ei urakkakoodia): 1004 Tie 4 Jakomäki (6,5 km), 1034 Tie 3 Pirkkola (8,1 km), 1115 Tie 7 Itäsalmi (10,4 km). Asemat käsitellään kuten Vantaalla: tienpinta kaistalta 1 (Pirkkola kaistalta 3), sama lähin tiekohta Digitrafficin ennusteelle, Pirkkolan tila rajattu (v18) ja opittu tienpintakorjaus Vantaan `data/learn.json`:sta (samat asemat, samat rivit).
- **Oma tienpintamalli** (tm/latest.json) kuten Vantaalla: Jakomäki ja Itäsalmi mallista, Pirkkola varaketjulla. Lähteet-rivillä "Oma tienpintamalli 2/3 asemaa" on normaali tila.
- **Suola:** asemien suola-anturi kertoo maantien suolauksesta, ei kaduista. Herttoniemellä tie lasketaan aina suolaamattomaksi (jäätymispiste ei suojaa, ei Harjaa, ei merkintää): ei suolan kestoa, suolanauhaa eikä "Suolaa tiellä" -riviä. Säännöt v25 ennallaan; Vantaan ja Salon laskenta ei muuttunut.
- **Ilmatieteen laitos:** ennustepiste 60,195 N 25,035 E, havaintoasema Helsinki Kumpula (101004).
- **Kelikamerat:** Digitrafficin kamerat 8 km säteellä ennustepisteestä ja lähiasemien omat kamerat, lähimmät ensin, enintään 8.
- **Sivulla:** Tilanne (rivi "Ei mittauksia urakan kaduilta…", päätöslaatikko 10 h ja ruudut), Liukkausennuste, Lähiasemat (ent. Tiesääasemat), Kelikamerat, Tilannekartta (asemat, kamerat, sadetutka, varoitukset ja linkit; paikannimet, ei tieverkkoa).
- **Ei Herttoniemellä:** toteumat ja työt, reittiosuudet ja tieverkko, Jälkiselvitys, Viime yö, Naapuriurakat, Toimenpidetarve-kortit ja Kelikatsaus (päätöslaatikko kertoo saman), Tuleva yö -nauha, Seuranta, suolamerkintä, puhelinilmoitukset, varjokomento ja aamuvertailu, Päivystyskirja, RoadSurf, liikennetiedotteet ja kuvapankki. Lähteet-luettelossa ei Tieennuste-, Toteumat- eikä Tiedotteet-riviä; "Tieennuste asemille" = asemien oma tiekohta (3/3).
- **Keruu (keli-data.yml):** Herttoniemen keruu ja pohdinta Salon jälkeen, `continue-on-error`; pohdinta myös kevyessä ajossa. Lähteiden tila myös `herttoniemi/data/lahteet.json` ja `lahteet-KK.csv`.
- **Testi:** keruu ja sivu samoilla tallennetuilla vastauksilla ja jäädytetyllä kellolla ennen ja jälkeen: Vantaan ja Salon keruun tiedostot (data/, salo/data/) tavu tavulta samat, pohdinta (pohdinta.json) sama ja sivun kaikkien välilehtien näkyvä teksti ja Lähteet sama. Sääntötesti 1512 tapausta, suola- ja tm-testit ennallaan. Herttoniemi tallenteella ja livenä: 3 asemaa, samat tiekohdat kuin Vantaalla, tm 2/3, suola 0, 8 kameraa, ei sivun virheitä.
- **Coworkille (vikatilanneohje):** Herttoniemen vika ei estä Vantaan eikä Salon keruuta. Jos `?u=herttoniemi` näyttää vanhaa tai "Keruu" on keltainen/punainen, katso keli-data.yml:n askeleet "Herttoniemi – keruu" ja "Herttoniemi – pohdinta" (`herttoniemi/data/lahteet-KK.csv` kertoo lähteiden tilan joka täydestä ajosta). "Oma tienpintamalli 2/3" on normaali (Pirkkola ei ole mallissa); 0/3 = tm/latest.json vanha (sama vika kuin Vantaan ls2-ohjeessa). Opittu korjaus tulee Vantaan learn.json:sta, joten Vantaan keruun vika näkyy myös Herttoniemellä. Kelikamerat ja asemat ovat sivun 24 h välimuistissa.
- **Perutaan:** `URAKAT.herttoniemi` pois laskenta.html:stä ja collect.mjs:stä (liput `noSalt`, `noWorks`, `noRoads`, `lite`, `stSegs`, `tm`, `cam`, `off` ovat vain Herttoniemellä), keli-data.yml:stä Herttoniemen askeleet ja polut, kansio `herttoniemi/`.
## 2.12.2026: Sääntötesti st3b: kuura-vara ja todellinen jäätymispiste (ei sääntömuutosta)
Kierroksen 3b koe Samulin pyynnöstä 2.12. Säännöt pysyvät versiona v25. Muunnelmat on tallennettu laskentasäilöön (testit/ehdotukset/st3b-K1-A.patch, raportti st3b-saantotesti.md), mutta niitä ei ole otettu käyttöön.

**Asetelma**

- **Jakso:** yöt 2.–3.11. … 1.–2.12. (7 957 laskentaa).
- **Asemat:** tm-asemat (10) ja varaketju erikseen.
  - Varaketjussa on vain Keimola 1041, koska Pirkkola 1034 puuttuu arkiston jälkiajosta.
- **Totuus:** D (olosuhde, kaista 1).
- **Indeksi:**
  - v25 = nykyinen.
  - K1 = kuura-osa ja kuurakertymä tm − 0,5 °C:n tienpinnalla, vain tm-tunneilla. Muu indeksi ja varaketju pysyvät ennallaan.
  - A = suolakerroin anturin todellisella jäätymispisteellä (−6 °C:n korvaus pois).
  - K1A = molemmat.
- **Kuuratotuus:**
  - D0 = nykyinen.
  - DB = mitattu kuurakertymä kasvaa vain tunteina, joina tie ei ole suolattu. Suolattu = anturi ≤ −1 °C (−6-sääntö) ja tie > −5,7 °C, eli sama ehto kuin indeksissä.
  - DB2 = kuten DB, mutta vain jos tie oli suolattu jo klo 18.
  - Kuura-asemayöitä on D0:lla 28, DB:llä 24 ja DB2:lla 26.
- **Hälytys:**
  - Kuurahälytys = kuura-osa ≥ 50, vaikka syyksi näkyisi toinen osa.
  - Erikseen indeksi ≥ 50 mistä tahansa syystä, verrattuna koko olosuhteeseen.
  - Yö = jokin ennustetunti klo 18–08, ennakko 0–12 h.
  - Ennakko 6 h / 12 h: jokin ajo vähintään 6 / 12 h ennen totuuden alkua hälytti ±2 h:n sisällä siitä.

**Kuurahälytys (kuura-osa ≥ 50)**

Sarakkeet:

- yöt (jokin asema) osui / turha / ohi;
- ennakko 6 h / 12 h;
- tm-asemayöt osui / turha / ohi;
- hälytystunnit +6 h tm / varaketju.

Keimolassa kaikissa yhdistelmissä 2 / 10 / 2.

| Indeksi | D0 | DB | DB2 |
|---|---|---|---|
| v25 | 8/7/0 · 7/5 (8:sta) · 20/26/1 · 60/44 | 7/8/0 · 6/4 (7:stä) · 17/29/0 | 8/7/0 · 7/5 · 19/27/0 |
| K1 | 8/8/0 · 7/6 · 20/58/1 · 168/44 | 7/9/0 · 6/5 · 17/61/0 | 8/8/0 · 7/6 · 19/59/0 |
| A | 8/7/0 · 7/5 · 21/27/0 · 67/44 | 7/8/0 · 6/4 · 17/31/0 | 8/7/0 · 7/5 · 19/29/0 |
| K1A | 8/8/0 · 7/6 · 21/58/0 · 189/44 | 7/9/0 · 6/5 · 17/62/0 | 8/8/0 · 7/6 · 19/60/0 |

**Indeksi ≥ 50 (mikä tahansa syy) vs. koko olosuhde**

Yöt ovat 12 / 6–7 / 0 kaikilla yhdistelmillä. Keimolassa 8 / 4 / 2, varaketjun hälytystunnit +6 h 74.

| Indeksi | Yöt | Ennakko 6 / 12 h (12:sta) | tm-asemayöt D0 / DB / DB2 | +6 h tm |
|---|---|---|---|---|
| v25 | 12/6/0 | 7 / 5 | 46/59/4 · 45/60/3 · 46/59/3 | 404 |
| K1 | 12/7/0 | 8 / 7 | 46/72/4 · 45/73/3 · 46/72/3 | 485 |
| A | 12/6/0 | 7 / 5 | 47/59/3 · 45/61/3 · 46/60/3 | 416 |
| K1A | 12/7/0 | 8 / 7 | 47/72/3 · 45/74/3 · 46/73/3 | 507 |

**Puhelinviestit (np3-toisto)**

- **v25:** 18 viestiä.
- **K1:** 19 viestiä. Muutokset v25:een:
  - uusi viesti 4.11. klo 02.17 (Tie 148, 4, 50);
  - 7.11. klo 00.17 → 6.11. klo 22.17;
  - 9.11. klo 01.17 → 00.17;
  - 15.11. lisää teitä 7 ja 4;
  - 27.11. lisää Tie 50.
- **A:** 18 viestiä. Muutos: 15.11. klo 00.17 (Tie 3, 50) → 14.11. klo 23.17 (Tie 148).
- **K1A:** 19 viestiä (molempien muutokset).

**Muuttuneet yöt (jokin asema), vertailu v25 × D0**

- K1 ja K1A: 7.11. oikein → turha, kaikilla totuuksilla ja kummallakin hälytysmäärittelyllä.
- DB: kuurahälytyksessä lisäksi 20.11. osui → turha.

**Muuttuneet asemayöt, kuurahälytys, vertailu v25 × D0**

Sulkeissa: mitattu kertymä °C·h, pienin kitka ja suolaus. "klo 18" = suolattu jo klo 18; Brobölentiellä ei ole kitkatietoa.

- **v25 × DB (4):**
  - Brobölentie 1117:
    - 14.11. osui → turha (11,4 → 1,5; suolattu yöllä);
    - 20.11. osui → turha (4,4 → 2,5; yöllä);
    - 8.11. ohi → oikein (5,6 → 0; klo 18).
  - Vantaankoski 1193 28.11. osui → turha (4,2 → 2,9; kitka 0,81; klo 18).
- **v25 × DB2 (2):** 1117 8.11. ja 1193 28.11. kuten yllä. Urakan yöllä suolaamat 14.11. ja 20.11. pysyvät osumina.
- **A × D0 (2):**
  - 1117 8.11. ohi → osui (5,6; klo 18).
  - 1117 22.11. oikein → turha (1,7; klo 18).
- **A × DB (5):**
  - v25 × DB:n kolme osui → turha -yötä;
  - 1117 22.11. oikein → turha;
  - 1117 8.11. ohi → turha.
- **A × DB2 (3):** 1117 22.11. oikein → turha, 1117 8.11. ohi → turha ja 1193 28.11. osui → turha.
- **K1 × D0 (32), kaikki oikein → turha.** Mitattu kertymä 0–3,2, pienin kitka 0,18–0,82:
  - Jakomäki 1004: 22.11., 29.11.
  - Kytömaa 1005: 3.11., 20.11. (3,2), 21.11., 22.11., 26.11., 29.11.
  - Sipoonlahti 1011: 3.11., 8.11., 21.11., 22.11., 29.11.
  - Ilola 1036: 21.11., 22.11., 26.11.
  - Porttipuisto 1049: 21.11., 26.11. (2,4)
  - Suutarila 1084: 8.11., 22.11.
  - Suutarila 1085: 14.11., 29.11.
  - Itäsalmi 1115: 3.11., 8.11.
  - Brobölentie 1117: 5.11., 7.11., 13.11., 21.11., 22.11.
  - Vantaankoski 1193: 5.11., 20.11. (2,7), 25.11.
  - Ilola 22.11. (kitka 0,18) ja Sipoonlahti 22.11. (0,30) olivat liukkaita muusta syystä. Indeksin ≥ 50 vertailussa ne ovat osumia jo v25:llä.
- **K1 muilla totuuksilla:**
  - K1 × DB (36) = K1 × D0 + v25 × DB.
  - K1 × DB2 (34) = K1 × D0 + v25 × DB2.
- **K1A:**
  - K1A × D0 (33) = K1 × D0 + 1117 8.11. ohi → osui.
  - K1A × DB (36) ja K1A × DB2 (34): kuten K1, mutta 1117 8.11. ohi → turha.

**Muuttuneet asemayöt, indeksi ≥ 50**

- **K1 × D0 (13), kaikki oikein → turha:**
  - 1036 26.11.;
  - 1115 3.11. ja 8.11.;
  - 1005 3.11., 26.11. ja 29.11.;
  - 1049 26.11.;
  - 1011 3.11. ja 8.11.;
  - 1084 8.11.;
  - 1085 14.11.;
  - 1117 7.11.;
  - 1193 25.11.
- **v25 × DB:** 1117 20.11. osui → turha; 1117 8.11. ohi → oikein.
- **v25 × DB2:** 1117 8.11. ohi → oikein.
- **A × D0:** 1117 8.11. ohi → osui.
- **A × DB:** 1117 20.11. osui → turha ja 8.11. ohi → turha.
- **A × DB2:** 1117 8.11. ohi → turha.

**Sääntötestin 1 512 tapausta**

- K1 ei muuta mitään, koska tapauksissa ei ole tm:ää.
- A ja K1A antavat samat tulokset:
  - perus: 13 laskentaa muuttuu ja hälytystunteja tulee 64 lisää, 0 pois. Asemat Brobölentie 11, Keimola 1 ja Suutarila 1084 1; päivät 8.11. (9), 15.11. (3) ja 13.11. (1);
  - korjaus: 13 laskentaa, +55;
  - suola (synteettinen anturi −3 °C): 293 laskentaa, +345, 0 pois.

**Havaintoja (päätös Samulilla)**

- K1 ei tuonut tm-asemille yhtään uutta osumaa. Ainoa ohi (1117 8.11.) jää ennalleen, ja turhia kuura-asemayöitä tulee 32 lisää.
- A vaikuttaa vain Brobölentiehen. Sen anturi näytti marraskuussa enimmäkseen −1…−3 °C.
- DB2 poistaa totuudesta vain klo 18 jo suolatut yöt.

**Testit:** laskentasäilön sääntötesti on v25:llä ennallaan; muunnelmat ajettiin vain lipuilla.

**Perutaan:** ei mitään peruttavaa, koska käytössä oleviin sääntöihin ja sivuun ei tehty muutoksia.

**Coworkille:** tulokset asialistaa varten (määräaika to 10.12.).
- Muunnelmat ovat laskentasäilössä lippujen takana: `o.kuuraVara` ja `o.tfTosi`.
- Samassa yhteydessä korjattiin 2.12. selvityksen jäätymispisteet, ks. alla (Vantaankoski ja Brobölentie: anturin lukema vs. korvausarvo −6).

## 2.12.2026: Pistemäinen suolaus: täysi yö mediaanina (sp2, ei sääntömuutos)
Samulin päätös 2.12. Urakan täysi suolausyö lasketaan nyt kauden suolausöiden mediaanina (ennen kolmen suurimman yön keskiarvo). Lumisadeyönä suolataan ja aurataan koko yö, ja muutama sellainen yö olisi nostanut rajaa niin, että tavalliset suolauskierrokset olisivat näyttäneet pistemäisiltä. 15 %:n raja on ennallaan.

- **Vantaa:** täysi yö 2 033 → 1 402 min, raja 305 → 211 min. Pistemäiset yöt samat: 19.10. (201 min), 3.11., 29.11. ja 30.11.
- **Koko Suomi (suomi.py su12, suoraan mainiin):** pistemäisiä urakkayöitä 308 → 74, suolausurakkayöt 1 163 → 1 089 (ennen sääntöä 1 163). Ennakoivien suolausten mediaani 17 % → 20 % ja ennen liukkautta ehtineiden 27 % → 36 %.
- **Testi:** testit/suola.test.mjs ok (myös lumiyötapaus: kolme 6 000 min yötä ei vie rajaa). Sääntötesti ennallaan.
- **Perutaan:** collect.mjs saltRef kolmen suurimman keskiarvoksi (sp1); suomi.py su11.

## 2.12.2026: Lähteet-luetteloon oma tienpintamalli (ls2, ei sääntömuutos)
Coworkin pyyntö 2.12. Kelisivun Lähteet-luettelossa (ja data/lahteet.json:ssa) on uusi rivi **Oma tienpintamalli** (avain `tm`).

- **Vihreä (ok):** Tiesää-arkiston tm/latest.json on enintään 75 min vanha. Esimerkki: "päivitetty 23 min sitten · 10/12 asemaa".
- **Keltainen:** tm on yli 75 min vanha tai puuttuu. Silloin indeksi käyttää kaikilla asemilla varaketjua. Esimerkit: "vanha 2 h · varaketju 12/12 asemaa" ja "puuttuu · varaketju 12/12 asemaa".
- **Asemien määrä** lasketaan samasta laskennasta kuin sivupaatos.json:n now.tienpinta. Pirkkola (1034) ja Keimola (1041) eivät ole mallissa, joten 10/12 on normaali tila eikä tee rivistä keltaista.
- **Kuukausiloki:** data/lahteet-KK.csv sai sarakkeen `tm`. Joulukuun vanhoille riveille sarake on tyhjä.
- Ei puhelimeen. Indeksin laskenta ei muuttunut.
- **Coworkille (vikatilanneohje):** keltainen "Oma tienpintamalli" tarkoittaa, että tm_varjo.py:n ajo (arkisto.yml :11/:41 UTC) ei ole päivittänyt tm/latest.json:ia yli 75 minuuttiin. Sivu toimii silti varaketjulla (kaista 1 + opittu korjaus), joten liukkausindeksi ei katkea, mutta tarkkuus on v24-tasoa. Korjaus: katso Tiesää-arkiston arkisto.yml:n viimeisin ajo ja tm_varjo.py:n virhe.
- **Testi:** sivun vientiajo (pohdinta) kolmessa tilassa: tuore → ok 10/12, 2 h vanha → keltainen 12/12 varaketju, puuttuu → keltainen. Sääntötesti 1512 tapausta ennallaan.
- **Perutaan:** laskenta.html `srcTm()` ja `tm` SRC_ORDERista; keli-data.yml KEYS ilman `tm`.

## 2.12.2026: Pistemäinen suolaus ei ole urakan suolaus (sp1, ei sääntömuutos)
Samulin päätös 2.12. Ennen yksikin Harjan suolauskirjaus urakan tiellä kirjautui Päivystyskirjaan ja aamuvertailuun "urakka suolasi". Nyt urakka suolasi vasta, kun yön suolausminuutit ovat vähintään 15 % urakan täydestä suolausyöstä.

- **Täysi suolausyö:** kauden kolmen suurimman yön suolausminuuttien keskiarvo, urakan omista tiedoista. Raja kasvaa kauden mukana, ja vanhat yöt arvioidaan aina uudelleen samalla rajalla.
- **Vantaa nyt:** täysi yö 2 033 min, raja 305 min. Täydet suolausyöt olivat 947–2 815 min.
- **Pistemäinen suolaus:** näkyy aamuvertailussa, Viime yössä ja Päivystyskirjassa minuutteineen ("pistemäinen suolaus (150 min, raja 305 min)"), mutta ei ole urakan suolaus eikä laske ehdotuksen ja urakan yhtäpitävyyteen.
- **Muuttuneet yöt (Vantaa):**
  - 19.10. (201 min): yhtäpitävyys kyllä → ei.
  - 3.11. (60 min): yhtäpitävyys ei → kyllä. Urakan tulos "turha" → "oikein".
  - 29.11. (150 min): yhtäpitävyys kyllä → ei. Urakan tulos "osui" → "ohi": yöllä oli olosuhde, mutta urakka suolasi vain pistemäisesti.
  - 30.11. (64 min): yhtäpitävyys ei → kyllä. Urakan tulos "turha" → "oikein".
- **Koko Suomi (Tiesää-arkisto suomi.py su11, suoraan mainiin):**
  - Sama 15 %:n sääntö jokaiselle urakalle sen omasta täydestä yöstä. Arkistossa minuutit lasketaan vain asemien 1 km säteeltä, joten luvut ovat pienempiä kuin keruussa; suhde toimii silti.
  - Kausi 12.10.–1.12. laskettiin uudelleen. Suolausurakkayöt 1 163 → 855 (308 pistemäistä). Ennakoivien suolausten mediaani 22 % → 17 % ja liukkautta ennen ehtineiden mediaani 40 % → 27 %.
  - Samassa uudelleenlaskennassa B:n jumiutuvan kitka-anturin sääntö tuli vanhoille öille: 15 urakkayötä ei enää ole havaittua liukasta.
- **Testi:** testit/suola.test.mjs ok (rajat, merkintä oikealla datalla, toinen ajo ei muuta mitään). Sääntötesti 1512 tapausta ennallaan.
- **Perutaan:** collect.mjs sp1 pois (remarkNights, backfillSalt, evalCommandin urakkaTila → `ws = N.works.salt.n`), laskenta.html pistTxt, rakenna.py runsU/suolaPist ja kirja.html pistemäinen-tekstit; suomi.py su10 ja `python3 suomi.py --alku 2026-10-12`.

## 2.12.2026: Miksi kuura-osa jäi alle 50:n kolmena kuurayönä (selvitys, ei muutosta)
Coworkin pyyntö 1.12. ja 2.12. Kolme kaistan 1 kuurayötä, joita oma tienpintamalli (v25) ei ennustanut kuurana: Itäsalmi (1115) ja Vantaankoski (1193) 28.–29.11. sekä Brobölentie (1117) 20.–21.11. Tutkin ajot uudelleen nykysäännöillä (v25) tunti kerrallaan: ennustettu kertymä, ennustettu ja mitattu kastepiste, jäätymispiste ja kuura-osa. Lisäksi laskin, mitä olisi tullut, jos kastepiste olisi ollut mitattu.

Kuura-osa = kertymä/8 × suolakerroin. Suolakerroin on 1, kun tienpinta on enintään 0,3 °C jäätymispistettä lämpimämpi. Muuten se on 0,3. Kun jäätymispisteanturi näyttää −1 °C tai kylmempää, jäätymispisteenä käytetään −6 °C (päätös ts2).

- **Itäsalmi 28.–29.11.: syy oli ennustettu kastepiste.**
  - Illan ajoissa klo 16–20 ennustettu kastepiste oli −3,0…−3,4 °C, mitattu noin −1,9 °C. Ennustettu kertymä jäi 0,2–2,0 °C·h:iin ja kuura-osa 3–25:een.
  - Suolakerroin oli 1, eli suola ei pienentänyt lukua.
  - Mitatulla kastepisteellä ja oman mallin tienpinnalla kertymä olisi ollut 5,6–7,9 °C·h ja kuura-osa 70–99.
  - Klo 15.05 ajossa kuura-osa oli 58 (kertymä 4,6). Indeksin syyksi näkyi kuitenkin Digitraffic (89), koska syyksi näytetään vain suurin osa.
  - Indeksi oli koko yön vähintään 50: Digitraffic 73–90 ja märkä tie jäätyy 81–92. Varoitus annettiin, mutta ei kuurana.
- **Vantaankoski 28.–29.11.: syy oli suolakerroin (päätetty sääntö).**
  - Jäätymispisteanturi näytti −0,8…−1,7 °C (kaista 1, klo 15–08). Koska lukema oli enimmäkseen −1 °C tai kylmempi, sääntö käytti jäätymispisteenä korvausarvoa −6 °C (korjattu 2.12.: aiemmin tässä luki virheellisesti, että anturi näytti −5…−6 °C; se oli korvausarvo). Oma malli piti tien noin −2…−4 asteessa, eli yli 0,3 °C korvausarvoa lämpimämpänä. Siksi suolakerroin oli 0,3.
  - Ennustettu kertymä oli 4,1–4,5 °C·h, kuura-osa 15–17. Mitatullakin kastepisteellä (6,5–8,8 °C·h) kuura-osa olisi jäänyt enintään 30:een.
  - Indeksi ei noussut yöllä yhdessäkään ajossa 50:een (suurin 44). Tämä oli todellinen ohitus.
  - Vanhoilla säännöillä (v24) tie oli kylmempi (−5,6 °C), eli 0,3 °C:n sisällä jäätymispisteestä. Siksi kerroin oli 1 ja kuura-osa 100.
  - Ristiriita on kahden päätetyn säännön välillä. Olosuhdetotuus (D) laskee kuurakertymän suolasta riippumatta. Indeksi pitää suolattua tietä paljon pienempänä kuurariskinä.
- **Brobölentie 20.–21.11.: syy oli tienpinnan ennuste ja myöhäinen suolaus.**
  - Illan ajoissa klo 15–22 oma malli piti tien +3,7…+4,9 °C:ssa. Kuuraa ei ennustettu, ei myöskään mitatulla kastepisteellä (kertymä 0). Kastepiste ei siis ollut syy.
  - Yöllä oman mallin tie oli liian lämmin, esimerkiksi klo 04 +0,2 °C, kun mitattu oli −1,5 °C.
  - Klo 03.05 ajossa kuura-osa oli 66 (kertymä 5,3 klo 07). Indeksin syyksi näkyi märkä tie jäätyy (85).
  - Klo 04 jälkeen jäätymispisteanturi laski −4…−12 °C:een (suolaus; korjattu 2.12.: aiemmin tässä luki −5…−6 °C, joka oli laskennan korvausarvo). Siitä alkaen suolakerroin 0,3 piti kuura-osan alle 20:n.
  - Indeksi oli klo 01.05 ajosta alkaen vähintään 50 (märkä tie jäätyy 85–93).
- **Arvioinnin vinouma (ei sääntö eikä tuotannon virhe):** C:n arvioinnissa yö laskettiin kuurahälytykseksi vain, jos indeksin syy oli kuura. Itäsalmessa ja Brobölentiellä kuura-osa ylitti 50, mutta syyksi näkyi toinen osa. Kuura-öiden luvut (tm ennusti 17/21) ovat siksi varovaisia.
- **Toteutusvirhettä ei löytynyt.**
  - Itäsalmi johtui sääennusteen kastepisteestä.
  - Vantaankoski johtui päätetystä suolasäännöstä.
  - Brobölentie johtui oman mallin tienpinnasta ja yöllä tehdystä suolauksesta.
  - Laskenta toimi kaikissa kolmessa niin kuin säännöt sanovat.
- **Ehdotus Samulille (ei tehty):** jos suolatun tien kuura halutaan näkyviin, suolakertoimessa voisi käyttää anturin todellista jäätymispistettä −6 °C:n sijaan. Toinen vaihtoehto on jättää suolattu tie olosuhdetotuuden kuurasta pois. Kumpikin on sääntömuutos ja vaatii päätöksen.
- **Coworkin 9–11 °C·h:** en saanut lukua toistettua. Laskin oman mallin toteutuneella tienpinnalla (ennusteet 2, 4 ja 6 h etukäteen) ja mitatulla kastepisteellä illasta klo 15 aamuun klo 08. Itäsalmen kertymä oli 3,6–7,3 °C·h ja Vantaankosken 5,7–8,5 °C·h. Jos puolen tunnin rivit lasketaan tunteina, luvut kaksinkertaistuvat (7–17). Cowork vahvisti 2.12.: sen skripti oli muuntanut kastepisteen jääpisteeksi (pakkasella 0,2–0,6 °C lämpimämpi), säännöt käyttävät kastepistettä sellaisenaan; luvut yllä ovat oikein. Johtopäätös ei kuitenkaan muutu: Itäsalmessa mitatulla kastepisteellä kertymä ylittää 4 °C·h, Vantaankoskella suolakerroin pitää kuura-osan alle 50:n joka tapauksessa.
- **Testi:** sääntöihin ei koskettu. Sääntötesti 1512 tapausta ennallaan.
- **Perutaan:** ei perutavaa (pelkkä selvitys).

## 1.12.2026: Vanhat yöt kaistalle 1 (D1, ei sääntömuutos)
Coworkin tarkistus 1.12.: ennen 26.11. tallennettujen rivien kuurakertymä (fr_acc) ja tienpinta olivat kylmimmältä kaistalta, vaikka päätös (ka1) oli kaista 1. Siksi D:n olosuhdetotuus piti vanhoina öinä kuurana asemia, joilla kaistan 1 kertymä oli lähes 0 (esim. Itäsalmi 3.11. ja Suutarila 14.11.).

- **Muutos:** keruu laskee vanhojen rivien tienpinnan kaistalta 1 (data/tr1-vanhat.csv) ja kuurakertymän uudelleen samalla laskentaketjulla kuin keruu.
  - Tarkistus: vanhalla tienpinnalla ketju toistaa tallennetut kertymät 0,04 °C·h:n tarkkuudella (22 848 riviä).
  - Pirkkolassa ja Keimolassa ei ole kaistaa 1, joten ne pysyvät ennallaan, samoin yksittäiset aukot.
  - Aamuvertailu (backfillD) ja valmiiden öiden yhteenvedot (data/nights) lasketaan kerran uudelleen. Samalla vanhat yöt saavat Viime yöhön D:n olosuhdetotuuden, jota niillä ei vielä ollut. Harjan työt ja kamerat jäävät öille ennalleen.
  - Seuranta (tuloskortti), Osuiko sivu? ja oppimisen osumat käyttävät samoja rivejä.
- **Kaistan 1 vaikutus, 47 yötä (15.10.–30.11.):**
  - Tarve-asemayöt 78 → 66, tarve-öitä 16 → 12.
  - Varoitti ajoissa 58 → 47, ohi 20 → 19, turhat hälytystunnit 773 → 853.
  - Kuura poistui tarpeesta 14 asemayöstä, esimerkiksi:
    - Itäsalmi 3.11. (kertymä 4,6 → 0) ja 20.10. (7,4 → 0,6);
    - Suutarila 14.11. (4,7 → 0);
    - Kerava Kytömaa 3.11. (6,6 → 1,9), 5.11. (5,3 → 0,5) ja 22.11. (5,3 → 0,4);
    - Porttipuisto 6.11. (7,3 → 1,8).
- **Viime yö (data/nights):** yhteenvedot olivat vielä vanhalla (ennen D:tä) määritelmällä. D:n ja kaistan 1 jälkeen tarve-asemayöt 82 → 66, tarve-öitä 16 → 12, turhat hälytystunnit 1 089 → 853.
- **Aamuvertailu:** totuus muuttui kahtena yönä ilman kuittausta, 17.10. ja 20.10. (liukas → ei). Kuitatuista öistä (3.–22.11.) kuittaus ratkaisee edelleen. Asemakohtaiset tulokset muuttuivat 3., 5., 6., 13., 14. ja 20.11. (esim. 14.11.: aiheellinen 6 → 5, ohi 4 → 3).
- **Seuranta (Osuiko liukkausennuste?):** liukkaita öitä viikoilla 42, 43, 45 ja 46 yksi vähemmän (vko 45: 4 → 3).
- **Päivystyskirja:** luvut ennallaan.
  - Solukartta ja kertymäsolut olivat jo kaistalta 1 (Tiesää-arkisto).
  - Yön tulos ja tulostaulu tulevat kuittauksesta 3.–26.11.
  - Kuittaamattomilla öillä ennen 26.11. ei ollut tarvetta kummallakaan kaistalla.
- **C uudelleen kaistan 1 totuudella (tm-asemat 2.–30.11.):**
  - Mitattuja kuura-asemayöitä 31 → 21. v24 ennusti 20 (turhia kuurahälytysöitä 106), tm 17 (turhia 21).
  - Kymmenestä tm:n ohittamasta enää kolme on kuurayöitä: Itäsalmi 28.–29.11., Brobölentie 20.–21.11. (kaistan 1 kertymä 4,4) ja Vantaankoski 28.–29.11.
- **Testi:** sääntötesti 1512 tapausta ennallaan, tm-testi 7/7. Uudelleenlaskenta on ajettu kopiolla kelisivun datasta.
- **Perutaan:** collect.mjs `lane1Rows` pois (allN → all) ja `TV_D = 'D'`. data/nights-tiedostot palautetaan säilön historiasta.

## 1.12.2026: Oma tienpintamalli koko indeksiin (C, säännöt v25) – estoehto ohitettu Samulin päätöksellä
Samulin päätös 1.12.: C otetaan käyttöön, vaikka sääntötestin estoehto täyttyi (alempi merkintä "EI otettu käyttöön").
**Peruste:** v24 ennusti Itäsalmen kitkaliukkaat tunnit 28.11. klo 02.47 ja 03.47 väärästä syystä. Se ennusti kuuraa liian kylmällä tienpinnalla (−8…−10 °C, toteutunut −4…−5 °C), mutta kuuraa ei kertynyt ja liukkaus tuli lumesta (anturilla lunta 0,54 mm klo 03.11, molemmat kitka-anturit alhaalla). Kitkaliukkaiden tuntien osumat +2 h ja +6 h ennakolla olivat testissä samat.

- **Mitä muuttui:**
  - Indeksin tienpinta tulee koko indeksiin Tiesää-arkiston omasta tienpintamallista (tm/latest.json). Kuurarajat 4 / 8 °C·h pysyvät.
  - Märkä tie -termi käyttää tm − 0,5 °C, joten marginaali alkaa +1,5 °C:sta.
  - tm-tunneilla ei käytetä v17:n opittua korjausta.
  - Varaketju (kaista 1 + opittu korjaus + v17) on käytössä, kun tm puuttuu, on yli 75 min vanha tai asemaa ei ole mallissa (esim. Pirkkola, Keimola).
- **Sivu:**
  - Päätöslaatikon Miksi? kertoo lähteen, esim. "tienpinta: oma malli; varaketju: Tie 3 Pirkkola, Tie 3 Keimola".
  - sivupaatos.json saa kentän `tienpinta` (asema → oma malli / varaketju).
  - Sivu hakee tm:n 5 min välein.
- **Ennallaan:** puhelin, varjokomento ja koko Suomen jälkitarkistus. Jälkitarkistus laskee varaketjulla, koska sillä ei ole tm:ää jokaiselle ajolle. tm:ää (Coworkin) ei muutettu.
- **+12 h ennakon ero (kitkaosumat 14 → 8):** kaikki kuusi menetettyä ovat Itäsalmessa.
  - 28.11. klo 03.47–07.47 (ajot 27.11. klo 16–20): tm nousi ≥ 50:een vasta 28.11. klo 03.04–04.04 märkänä tienä, eli 0,7–3,7 h ennen tuntia ja vasta liukkauden alettua (klo 02.47).
  - Kuurana tm ennusti samat tunnit ≥ 50 jo 27.11. klo 07–10 (21–23 h ennen), mutta illan ajoissa indeksi laski alle 50:n.
  - 29.11. klo 09.47: tm ennusti tunnin jo 28.11. klo 14.05 (kuura 74) ja uudelleen 29.11. klo 03.05. Vain klo 22.05:n ajo jäi alle 50:n.
- **Kuura-asemayöt, joita tm ei ennustanut (10 / 31):**
  - Kerava Kytömaa 3.–4.11. (mitattu 6,6 °C·h, tm kuura enint. 39), 20.–21.11. (4,7; ei kuuraa syynä) ja 22.–23.11. (5,3; 9).
  - Porttipuisto 6.–7.11. (7,3; 36).
  - Suutarila 14.–15.11. (4,7; 39).
  - Itäsalmi 3.–4.11. (4,6; ei kuuraa syynä), 22.–23.11. (9,1; ei kuuraa syynä) ja 28.–29.11. (4,9; 31).
  - Brobölentie 20.–21.11. (4,6; 14).
  - Vantaankoski 28.–29.11. (4,2; 44).
  - Yhteistä: tm ennusti tienpinnan lämpimämmäksi kuin v24 (kuuratunneilla −2,4…+0,2 °C, v24 −5,6…+0,2 °C), ja ennustettu kertymä jäi seitsemänä yönä 0,7–3,1 °C·h:iin. Kolmena yönä se oli 4,5–5,3 °C·h, mutta kuura-osa jäi alle 50:n.
- **Testi:**
  - Laskennan sääntötesti: 1512 tapausta ennallaan (ilman tm:ää säännöt ovat samat kuin v24).
  - Uusi testit/tm.test.mjs: 7/7 ok.
  - Sivu ladattu selaimessa ilman virheitä.
  - Erittely: Vantaakeli-laskenta testit/ehdotukset/C-tm-saantotesti.md.
- **Perutaan:** collect.mjs ja laskenta.html `tm: tmArg(...)` pois (tai `tmMode: 'pois'`), `RULES_VERSION = 'v24'`, testit/odotettu.json edellisestä versiosta.

## 1.12.2026: Ennusteen totuus = olosuhde (D, ei sääntömuutos)
Samulin päätös säätökierroksella 3a (1.12.). Ennuste osui, jos yöllä toteutui jokin olosuhde: mitattu liukas (kitka, B:n rajauksella), kuurakertymä vähintään 4 °C·h (kaista 1, 6 h), märkä tie pakkasella tai lumi/jää anturilla. Pelkkä kitka on edelleen havaitun liukkauden ("liukas nyt") määritelmä.

- **Missä:** aamuvertailu, Viime yö, Päivystyskirjan yön tulos ja tulostaulu, Seuranta "Osuiko liukkausennuste?" sekä jälkitarkistuksen ennustearvio (Tiesää-arkisto retro.mjs rt9). Kuittaus ratkaisee edelleen, kun se on tehty.
- **Keruu:** yön yhteenvetoon (data/nights) asemakohtainen tarve, sen laji ja aika. Vanhat yöt lasketaan kerran uudelleen (backfillD). Varjokomennon yön tulos (komento.json → tosi) on nyt lähteeltään "olosuhde", kun kuittausta ei ole.
- **Jälkitarkistus:** raportin pääosa on olosuhdetotuus. Kitkatotuus ja vanha määritelmä jäävät vertailuksi. Esimerkki: 26.11. olosuhde osui 3 942, ohi 299, turhia 3 125; kitkatotuudella vastaavasti 1 413 / 67 / 2 412. 29.11. ohi oli 1 542 (paljon lunta/jäätä anturilla ja kuurakertymää koko maassa), mikä kannattaa katsoa seuraavalla kierroksella.
- **Testi:** laskennan sääntötesti 1512 tapausta ennallaan (säännöt eivät muuttuneet).
- **Perutaan:** collect.mjs `TOSI_V = 'D'` takaisin edelliseen ja nightSummaryn tarve pelkästä kitkasta; laskenta.html ja kirja.html D-haarat (tunnus D); retro.mjs rt8.

## 1.12.2026: Oma tienpintamalli koko indeksiin (C) – EI otettu käyttöön
Samulin päätös säätökierroksella 3a (1.12.): tm (Tiesää-arkisto tm/latest.json) koko indeksiin, märkä tie -termi tm − 0,5 °C, varaketju, kun tm puuttuu, on yli 75 min vanha tai asemaa ei ole mallissa. Ehto: jos uusi sääntö jättää ennustamatta mitatun kitkaliukkaan tunnin, jonka v24 ennusti, ei käyttöön.

- **Sääntötesti 2.–30.11.** (jälkitarkistus, 10 Vantaan tm-asemaa, 7 534 laskentaa; muualla maassa tm:ää ei ole, joten indeksi olisi ollut sama kuin v24):
  - Hälytystunnit (≥ 50) +6 h: 660 → 404, +12 h: 959 → 576. Lasku tulee lähes kokonaan kuurasta.
  - Kuurahälytysöitä 126 → 38, turhia 96 → 18. Mitatuista 31 kuurayöstä ennustettu 30 → 20.
  - Märät plusyöt (118 asemayötä), +2 h: seurantatunnit 25 → 19, hälytystunnit 15 → 12.
  - Kitkaliukkaat tunnit: +2 h 16 osumaa molemmilla, +6 h 6 molemmilla, +12 h 13 → 7. Mitatuista 19 tunnista ennustettu jollakin ennakolla 18 → 16.
- **Estoehto täyttyi:** Itäsalmi 28.11. klo 02.47 ja 03.47 (kitka 0,38, tie −4…−5 °C). v24 ennusti ne kuurana liian kylmällä tienpinnalla (−8…−10 °C), tm ennusti −6…−7 °C, eikä kuuraa kertynyt. Tämän vuoksi C jäi pois, ja säännöt pysyvät v24:ssä.
- **Talteen:** toteutus Vantaakeli-laskennassa testit/ehdotukset/C-tm-koko-indeksiin.patch ja tulokset C-tm-saantotesti.md. tm:ää (Coworkin tm_varjo.py) ei muutettu.
- **Perutaan:** ei mitään peruttavaa.

## 1.12.2026: Jumiutuva kitka-anturi (B, ei sääntömuutos)
Samulin päätös säätökierroksella 3a (1.12.). Kahden kitka-anturin asemalla toinen anturi voi jäädä näyttämään liukasta, vaikka toinen näyttää hyvää kitkaa.

- **Ristiriita:** toinen anturi alle 0,6 ja toinen vähintään 0,75 yhtäjaksoisesti yli 2 h (alle 60 min katko ei katkaise, pelkkä toisen anturin puuttuminen ei katkaise).
  - Puhelin: ei "Asema mittaa liukasta" -viestiä, kun ristiriita on kestänyt 2 h.
  - Totuus (komento.json, jälkitarkistus, suomi.py:n havaittu, Päivystyskirja): koko yli 2 h kestänyt jakso poistetaan jälkikäteen.
  - Kortti näyttää molemmat: "kitka 0,38 (toinen anturi 0,82)".
- **Päivystyskirja:** yön kuittaukseen asemakohtainen "Anturi väärässä?" -valinta. Valittu asemayö jää totuuden ja tulostaulun ulkopuolelle. Kenttä viedään om/kuittaukset.json:iin omana kenttänään (anturiVaarassa). Aamuajon vaiheet eivät muuttuneet.
- **Aineisto 12.10.–1.12.:**
  - Koko maa: 87 kahden anturin asemaa, 98 ristiriitajaksoa 31 asemalla, yhteensä 841,8 h. Totuuden kitkaliukkaat asematunnit 21 781 → 21 299 (−482), asemayöt 1 975 → 1 949 (−26).
  - Vantaa: 4 kahden anturin asemaa, 2 jaksoa, molemmat Itäsalmessa (1115): 22.11. klo 08.35–11.05 (2,5 h) ja 28.11. klo 12.05–20.05 (8,0 h), yhteensä 10,5 h. Kitkaliukkaat tunnit 35 → 22 (−13), asemayöt 7 → 7.
  - Puhelin 1.11.–1.12.: yksi viesti pois (28.11. klo 18.17 Itäsalmi, kitka 0,42, toinen anturi 0,82). Sen tilalle tuli 29.11. klo 06.47 Itäsalmi (kitka 0,57, toinen anturi 0,82), koska vuorokauden viestikiintiö vapautui.
- **Tiesää-arkisto:** retro.mjs rt9 ja suomi.py su10 suoraan mainiin (b2b1cdc6).
- **Testi:** sääntötesti 1512 tapausta ennallaan.
- **Perutaan:** collect.mjs fricConflict/stuckSpans-rajaus pois (kitkaTruth, notifyPlan, kitkaSlip), yonTotuus ilman anturiVaarassa-ehtoa; laskenta.html ja kirja.html tunnus B; retro.mjs rt8 ja suomi.py su9.

## 1.12.2026: Puhelin 18–18 ja mitattu liukas kahdesta lukemasta (np3, ei sääntömuutos)
Samulin päätös säätökierroksella 3a (1.12.).

- **Vuorokausi 18–18** (ennen 08–08): enintään yksi toimenpideviesti ja yksi "Asema mittaa liukasta" -viesti illasta seuraavaan iltaan. Illan klo 18 päätös pääsee näin aina puhelimeen.
- **Mitattu liukas vasta kahdesta peräkkäisestä lukemasta** (enintään 35 min välein), sama ehto kuin totuudessa.
- **Uudelleenajo 1.11.–1.12. nykysäännöillä (v24):** ennen 21 viestiä, jälkeen 23 (A ja B yhdessä). Erot:
  - Uusia illan klo 18.17 viestejä: 5.11., 13.11., 20.11., 21.11., 22.11., 23.11., 28.11. (Liukkaudentorjunta heti, Tie 7), 29.11. ja 30.11. (ennen samat päivät tulivat usein vasta aamulla klo 08.17 tai iltapäivällä).
  - Aamun klo 08.17 toimenpideviestit 14.11., 21.11., 22.11., 23.11., 27.11., 28.11. ja 29.11. jäivät pois, koska illan viesti oli jo lähtenyt samana vuorokautena.
  - Mitattu liukas: 21.11. Brobölentie 00.47 → 01.17; 22.11. Itäsalmi 08.47 → 09.17; 23.11. klo 03.47 Ilola (uusi, ennen kiintiö oli jo käytetty); 28.11. Itäsalmi 02.47 → 03.17; 28.11. klo 08.17 Itäsalmi pois (sama vuorokausi); 29.11. Itäsalmi 08.47 → 06.47.
- **Testi:** sääntötesti 1512 tapausta ennallaan.
- **Perutaan:** collect.mjs notifyPlan: `helDate(now - 8 * 36e5)` ja slipPrev-vahvistus pois (tunnus np3).

## 1.12.2026: Päivystyskirjan yöpaketti pienemmäksi (pk4, ei sääntömuutos)
Samulin päätös 1.12. Yöpaketti (data/kirja/yo-YO.json) oli 29.–30.11. 232–236 kt. Sivun tietokannan dokumenttiraja on 256 kt, ja yli menevä yö ei pääsisi sivulle. Suurin yksittäinen osa oli solujen tilat (s, 69 kt).

- **Solujen tilat tiivistetään aina:** tilat ovat yksi merkkijono, jossa sama tila peräkkäin kirjoitetaan kerran ja perään tulee määrä. Sivu purkaa sekä vanhat että uudet yöt, ja purettuna tilat ovat täsmälleen samat (tarkistettu kolmelta yöltä).
- **Koko samoilla tiedoilla ennen → jälkeen:**

| Yö | Ennen | Jälkeen |
|---|---|---|
| 28.11. | 220,7 kt | 172,4 kt |
| 29.11. | 234,3 kt | 180,1 kt |
| 30.11. | 232,5 kt | 163,5 kt |

- **Vahti:** jos paketti on silti yli 240 kt, rakenna.py karsii vähiten tärkeät osat tässä järjestyksessä: ajoviivat, ajokirjaukset ajokerroiksi, toimenpiteet tiiviiksi, seurannan koko maan jälkitarkistus ja tienpintaosuma, koko seuranta ja lopuksi koko Suomen kausi. Karsitut osat näkyvät yhteenvedossa (yht-YO.json, kenttä karsittu), joten yö menee aina perille. Ennen karsinta pysähtyi Suomen kauteen, eikä koko seurantaa voitu pudottaa.
- **Ennallaan:** sivun näkymät ja luvut sekä aamuajon vaiheet. Kehote ei muuttunut, eikä Coworkin ajastettua tehtävää tarvitse päivittää. Seuranta ja Suomen kausi pysyvät yöpaketissa. Erillistä kausi-dokumenttia ei tarvittu, koska tiivistys riitti tavoitteeseen (noin 190 kt).
- **Perutaan:** rakenna.py:ssä `pkg['s'] = out_s` ilman sPack-merkintää, ja vahti edelliseen versioon. Sivu lukee molemmat muodot.

## 1.12.2026: Tiesää-arkiston muutokset suoraan mainiin (työtapa, ei sääntömuutos)
Samulin päätös 1.12. GitHub säilyttää jokaisen PR:n viitteen ja sen koko historian pysyvästi, ja haara pitää historian tallessa, kunnes se poistetaan. Siksi Tiesää-arkiston kuukausittainen tiivistys (tiivistys.yml, kuun 1. päivä) ei pienentänyt säilöä: 19 PR-viitettä piti noin 410 MiB vanhaa historiaa, ja GitHubin 1 Gt:n suositus olisi täyttynyt noin helmikuun alussa.

- **Tiesää-arkisto:** muutokset tehdään suoraan main-haaraan aina tuoreen mainin päälle. PR:iä ei avata, eikä claude/- tai ccr-haaroja jätetä säilöön.
- **Jos push hylätään:** ei force-pushia eikä vanhan historian yhdistämistä. Muutos tehdään uudelleen uuden mainin päälle, koska kuun 1. päivän tiivistys korvaa mainin historian.
- **Jos istunto voi pushata vain omaan haaraansa:** siitä kerrotaan Samulille ennen muutosta, ja Cowork tekee työnkulun, joka vie muutokset mainiin ja poistaa haaran.
- **Cowork 1.12.:** säilön viisi vanhaa haaraa poistettiin (kaikki 19 PR:ää oli yhdistetty, sisältö on mainissa). Säilössä on nyt vain main.
- **Muut säilöt ennallaan:** Vantaakeli ja Vantaakeli-laskenta PR:inä kuten ennen. Vantaakeli-kuviin ei PR:iä.

## 1.12.2026: Aamun kuura-kuvat lopetettu (ku2, ei sääntömuutos)
Samulin päätös 1.12.: Tiesää-arkiston koko maan kuura-aamujen kamerakuvat (kuura-kuvat.yml) on lopetettu. Ajastus on poistettu, käsiajo jäi. Uusia kuvia ei tule kansioon kuura/kuvat/ eikä rivejä tiedostoihin kuura/data/kuura-YYYY-MM.csv.

- **Päivystyskirja:** yön kuvapaketti (kuvat-YO.json) ei jää tyhjäksi, koska siihen tulee edelleen kuvapankin (Vantaakeli-kuvat) kuvat hetkiltä, jolloin asema hälytti tai antoi kuuravaroituksen. Marraskuussa niitä oli useimpina öinä 2–4. Vain aamun kuura-kuvat (q-kuvat) loppuvat.
  - rakenna.py ei enää hae kuura-kuvia. Kuvapankin kuville ei enää varata kahta paikkaa kuura-kuvia varten (enintään 6 kuvaa kuten ennenkin).
  - Aamuajon kohta 3b (kuvien luokitus) jää, koska kuvapankin kuvat jatkuvat. Siitä poistettiin "aamun ensimmäiset valoisat kuvat". Sama muutos on tehty Päivystyskirjan Ohje-välilehteen ja kuvaosion selitteeseen.
  - kirja.yml: Tiesää-arkiston sparse-checkoutista poistettiin polut /kuura/meta/cams.json, /kuura/data/kuura-….csv ja /kuura/kuvat/….
- **Ennallaan:** yön kelaus (Vantaakeli-kuvat, 21 yötä). Jos kelausta pidennetään yli 21 yön, siitä kerrotaan Coworkille.
- **Perutaan:** rakenna.py `pick_images` ja kirja.yml edellisestä versiosta. Kuura-kuvien ajastus palautetaan Tiesää-arkistossa (kuura-kuvat.yml).

## 27.11.2026: Toimenpidekartassa urakat nimellä (ts2)
Samulin päätös 27.11. Koko Suomen toimenpidekartassa urakat näkyvät nyt nimellä (esim. "Heinola 22-27") koodin sijaan: valintalistassa, urakkalistassa, kartan korostuksessa ja urakan otsikossa. Nimet tulevat Väyläviraston hoitourakoiden aineistosta (Tiesää-arkisto `data/urakat/`, tieverkko.py tv3). Urakoitsijoita ei näytetä. Osoite toimii edelleen urakkakoodilla (`suomi/?u=149`). Koko Suomen yökooste pysyy ennallaan ilman nimiä.

- **Perutaan:** suomi/index.html, tunnus ts2: `u.nimi` takaisin `u.k`.

## 27.11.2026: Koko Suomen toimenpidekartta (ts1, uusi sivu, ei sääntömuutos)
Samulin pyyntö 27.11.: Heinolan toimenpidekartan tapainen sivu kaikille maanteiden hoitourakoille, ilman tiesääasemia, pelkät ajot kelattavaksi. Sivu: https://sambbor.github.io/Vantaakeli/suomi/

- **Urakan valinta:** Suomen kartalta (väri = ELY-alue) tai listasta. Urakat ovat urakkakoodeina ja ELY-alueina, ei nimiä eikä urakoitsijoita, kuten koko Suomen yökoosteessa. Osoite `suomi/?u=<koodi>&pv=<päivä>&jakso=night|day|full` avaa suoraan urakan ja jakson.
- **Kelaus kuten Heinolassa:** suolaus, auraus, hiekoitus, tasaus ja kelintarkastus kartalla, aikajana, toisto, koneet liikkeellä ja tiet (osuus urakan teistä, viimeisin kirjaus). Nyt-tila päivittyy 2 minuutin välein. Päivän voi valita 60 vuorokautta taaksepäin (Digitraffic antoi 27.11. ajoja ainakin 2 kk ajalta).
- **Ajoja ei tallenneta:** ne haetaan suoraan Digitrafficista. Tiesää-arkistoon tallennetaan vain urakoiden tieverkot (`data/urakat/`, noin 8 Mt, päivitys kerran kuukaudessa, tiedosto muuttuu vain tieverkon muuttuessa).
- **Erot Heinolan sivuun:** päätellyt suolausreitit puuttuvat (ne lasketaan vain Heinolalle). Paikannimet ovat likimääräisiä kuntakeskuksia.
- **Ei muuttunut:** kelikeskus, Heinolan sivu ja kaikki laskenta.
- **Perutaan:** poista kansio `suomi/` tästä säilöstä sekä Tiesää-arkistosta `data/urakat/`, `meta/tieverkko_suomi.json`, `.github/workflows/tieverkko-suomi.yml` ja tieverkko.py:n funktio `suomi()` (tunnus tv2).

## 27.11.2026: Vuosaaren asemat pois käytöstä (po2, ei sääntömuutos)
Samulin päätös 27.11.: tie 103:n asemat Vuosaari eteläinen (1071) ja Vuosaari pohjoinen (1073) on otettu pois käytöstä.

- **Keruu:** asemista ei tehdä rivejä, eivätkä ne ole mukana varjokomennossa, puhelinilmoituksissa, suolan seurannassa eivätkä vajaiden asemien lainauksessa.
- **Sivu:** asemat näkyvät harmaana merkinnällä "otettu pois käytöstä 27.11.2026". Ne eivät ole mukana liukkausennusteessa, korteissa eivätkä päätöksessä, eikä niitä lasketa vioiksi.
- **Liukkausennuste-taulukko** jättää nyt pois myös asemat, jotka ovat automaattisesti pois käytöstä (ei mittauksia yli 7 vrk:een, po1). Ennen ne laskettiin Digitrafficin tiekohtaennusteella.
- **28.11. lisäys (Samuli: "nämä asemat pois kaikesta datasta, tie ei ole käytössä"):** Vuosaari näkyi vielä Jälkiselvityksessä (yön kelaus luki vanhoja keruun rivejä) ja näytti siellä liukasta. Nyt asemat ja niiden lähikamerat eivät ole sivulla lainkaan, ei edes harmaana. Keruu poistaa ne kerran kaikista tallennetuista tiedostoista:
  - keruun rivit (obs, seg, roadsurf ja tr1-vanhat)
  - yöt ja yön yhteenveto (asemamäärät laskettu uudelleen)
  - varjokomennot, learn.json, roadsurf, stations.json ja index.json
  - Päivystyskirjan paketit (data/kirja)
  - tien 103 rivit

  Koekopiossa poistui 942 riviä ja 35 tiedostoa. Päivystyskirjan rakentaja (rakenna.py) ja RoadSurf-vertailu eivät enää ota asemia mukaan. Koko maan Tiesää-arkistoon asemat jäävät, ja Päivystyskirjan koko maan urakkakoodi 1073 (Etelä-Pohjanmaa) ei ole asema.
- **Perutaan:** poista `offSt` Vantaan urakan tiedoista (collect.mjs ja laskenta.html `URAKAT.vantaa`) ja `OFF_ST` rakenna.py:stä. Asemat palaavat seuraavassa keruussa, mutta poistettuja vanhoja rivejä ei palauteta (ne löytyvät git-historiasta).

## 26.11.2026: Testi – kuuran tienpinta omasta tienpintamallista kaistan 1 pohjalla (tm1, EI käytössä)
Sama testi kuin alla, mutta tienpinta on nyt kaistalta 1 (ka1). Kaistaeroa ei enää lisätä, koska sivu ja tienpintamalli käyttävät samaa kaistaa. Aineistona olivat Vantaan 13 asemaa 2.–26.11.: 6 289 laskentaa, joista 342 riviä (5 %) jäi varaketjulle. Nykyinen = ka1 ilman tienpintamallia, a = malli vain kuuraan, b = malli koko indeksiin.

- **Kuurakertymä +6 h:** ennuste on nykyisellä keskimäärin 0,59 °C·h, a:lla ja b:llä 0,13, kun mitattu on 0,31. Kuuratuntien tienpinnan virhe on −0,91 °C → +0,03 °C. Vähintään 4 °C·h:n ennusteita oli 322 → 71, turhat 218 → 22, ohi 69 → 124.
- **Indeksi ≥ 50, kuura-syy** (nykyinen / a / b): +2 h 66 / 41 / 41, +6 h 243 / 62 / 62, +12 h 364 / 69 / 69. Märkä tie jäätyy +6 h 73 / 77 / 24.
- **Olosuhde, osui / ohi / turha:**

| Ennuste | nykyinen | a | b |
|---|---|---|---|
| +2 h | 158 / 152 / 155 | 144 / 166 / 144 | 147 / 163 / 120 |
| +6 h | 215 / 95 / 376 | 162 / 148 / 256 | 166 / 144 / 223 |
| +12 h | 240 / 70 / 590 | 192 / 118 / 419 | 191 / 119 / 357 |

- **Kitka:** 12 liukasta kohdetuntia. Osumat pysyvät, +6 h:n turhat ovat 473 / 333 / 306.
- **Varjokomento ja puhelin** (2.–26.11.): toimenpideöitä 13 / 12 / 11, Liukkausriski-ilmoituksia 11 / 11 / 10. b jättää 11.11. pois, ja ilmoitus siirtyy myöhemmäksi 6.11. (22.07 → 00.09) ja 8.11. (00.09 → 01.08).
- **Huom:** mitattu kertymä (totuus) on keruun riveiltä ja vielä kylmimmästä kaistasta laskettu. Kaistan 1 mukaan mitattu kertymä olisi todennäköisesti hieman pienempi, joten tienpintamallin alakanttiin jäävä ennuste on osin näennäinen.

## 26.11.2026: Tienpinta on nyt kaistan 1 anturi (ka1, säännöt v24)
Samulin päätös 26.11. Alalla katsotaan yleensä kaistan 1 anturia. Sivu ja keruu valitsivat tähän asti asemalta kylmimmän kaistan, mutta Tiesää-arkisto, oma tienpintamalli ja Päivystyskirja käyttävät kaistaa 1. Arkiston (12.10.–26.11.) mukaan kaistat olivat öisin eri puolilla nollaa vain 2,5 %:ssa (Vantaa) ja noin 1,5 %:ssa (koko maa) tunneista, eikä tie silloin juuri ollut liukas.

- **Uusi tapa:** tienpinta on kaistan 1 anturi. Jos se puuttuu, on yli 2 tuntia vanha tai epäuskottava (yli 10 °C ilmaa kylmempi), käytetään kaistaa 2 (sitten 3 ja 4).
- **Samalta kaistalta tulevat** keli tai tienpinnan tila, jäätymispiste, suolan määrä ja muutosnopeus. Jos kaistalla ei ole keliä, keli haetaan muilta kaistoilta kuten ennenkin.
- **Ennallaan:** kitka (KITKA1/KITKA2 pienempi), vesi, lumi ja jää (anturi 1 tai 2) sekä vajaiden asemien lainaus (vh2).
- **Kaikki tienpintaa käyttävä seuraa:** liukkausindeksi, havaittu liukkaus (tie enintään +1 °C), kuurakertymä, suolan kesto, yön yhteenveto, varjokomento ja puhelin.
- **Kaista näkyy:** asemakortissa lukee "°C tie · kaista 1", ja meteogrammissa "Tienpinta (kaista 1)". Tiesääasemat-taulukossa on merkintä vain, jos käytössä on varakaista ("kaista 2").
- **Oppiminen:** keruun riveille tulee uusi sarake tr_lane (käytetty kaista). Opittu tienpintakorjaus ja ilman ero lasketaan vain kaistan tienpinnasta.
  - Vanhoille riveille kaistan 1 lukema (varalla kaista 2) haettiin Tiesää-arkistosta (lähin mittaus ±15 min) tiedostoon data/tr1-vanhat.csv.
  - Vantaalla löytyi 18 371 riviä 27 523:sta. Puuttuvat ovat 1.–11.10. (arkisto alkaa 12.10.), Pirkkola (arkistossa ei kaistoja 1–2) ja Keimola (tienpinta rajattu jo säännöissä). Salossa löytyi 16 718 riviä 18 051:stä (salo/data/tr1-vanhat.csv). Tämän päivän rivit puuttuvat, koska arkisto päivittyy viiveellä.
  - Kuuraennusteen tarkistus (frostFc) aloittaa alusta ka1-riveistä, koska vanhojen rivien mitattu kertymä on laskettu kylmimmästä kaistasta.
- **Vaikutus Vantaalla** (13 asemaa, 13.10.–26.11., Tiesää-arkiston syötteet, nykyinen → ka1):
  - Indeksi ≥ 50, kuura: +2 h 88 → 66, +6 h 301 → 248, +12 h 412 → 397.
  - Märkä tie jäätyy: +2 h 83 → 66, +6 h 88 → 73, +12 h 92 → 86. Muut syyt pysyvät lähes ennallaan.
  - Olosuhde (osui / ohi / turha): +2 h 170/148/176 → 158/160/155, +6 h 218/100/434 → 215/103/381, +12 h 245/72/629 → 240/77/616.
  - Kitka < 0,6: 12 liukasta kohdetuntia, osumat pysyvät (+6 h yksi ohi). Turhat: +2 h 270 → 247, +6 h 518 → 477, +12 h 694 → 678.
- **Vaikutus koko maassa** (12.10.–24.11., kitkatotuus):

| Ennuste | Turhat | Osumat |
|---|---|---|
| +2 h | 27 321 → 26 099 (−4,5 %) | 13 422 → 13 367 (−0,4 %) |
| +6 h | 39 183 → 37 998 (−3,0 %) | 12 493 → 12 405 (−0,7 %) |
| +12 h | 46 274 → 45 752 (−1,1 %) | 12 845 → 12 786 |

  Kuura-syyn hälytykset +6 h: 23 592 → 21 926.
- **Puhelin 1.–26.11. uudelleen ajettuna:** 14 → 13 ilmoitusta. Pois jäi 4.11. klo 01.09 Liukkausriski; tuona yönä anturit hälyttivät, mutta tiet olivat kuivat. Toimenpideöitä on edelleen 13, mutta toimenpidetunteja vähemmän öinä 3.11., 8.11., 19.11. ja 23.11.
- **Perutaan:** kaistavalinta takaisin kylmimmäksi kolmessa kohdassa ja RULES_VERSION = 'v23':
  - collect.mjs `stObsVals` (`lane = lanes[0]` → kylmin)
  - laskenta.html `normalizeStation`
  - Tiesää-arkiston retro.mjs `obsOf` (tai ympäristömuuttuja RETRO_LANE=min)

  Sarake tr_lane ja tiedosto tr1-vanhat.csv voivat jäädä, ja `learnFromRows` toimii myös ilman niitä.

## 26.11.2026: Testi – kuuran tienpinta omasta tienpintamallista (tm1, EI käytössä, sääntöversio ei muutu)
Testi 1.12. säätökierrosta varten. Coworkin selvityksen (claude/kuura_ennustevirhe_2026-11-26.md) mukaan sivun ennustama kuurakertymä on noin 2,5-kertainen mitattuun verrattuna, koska kuuratunteina ennustettu tienpinta (+6 h) on 1,0–1,3 °C liian kylmä.

- **Mitä tehtiin:** liukkaussääntöihin tuli variantti, joka on oletuksena pois päältä. Se ottaa tienpinnan Tiesää-arkiston omasta tienpintamallista (tm/latest.json).
  - Pisteet ovat 0 h (aseman mittaus nyt) sekä 2, 4, 6 ja 12 h.
  - Malli ennustaa kaistaa 1, sivu käyttää kylmintä kaistaa, joten pisteisiin lisätään kaistaero (mittaus nyt − mallin lähtöarvo), joka hiipuu 12 tunnissa.
  - Välitunnit lasketaan sääennusteen käyrällä kuten ennenkin. Digitrafficin kiinnitystä ja opittua korjausta ei lisätä. Kastepiste on ennallaan.
  - Jos asemaa ei ole mallissa tai ennuste on yli 75 minuuttia vanha, käytetään nykyistä laskentaa.
  - Sivu, keruu ja puhelin toimivat kuten ennen. Sääntötestin kaikki 1 512 tapausta pysyivät ennallaan.
- **Testiaineisto:** Vantaan 13 asemaa 2.–25.11., yksi laskenta tunnissa Tiesää-arkiston syötteillä. Tienpintamallin ennusteet tulivat tiedostosta tm/verif-2026-11.csv (lähin ajo ±20 min). Totuus on keruun rivit (obs-2026-11.csv).
  - Laskentoja oli 6 193. Näistä 312 riviä (5 %) jäi varaketjulle, koska mallin ajoa ei löytynyt. Kaikkiaan +2 h:n kohdalla tienpintamallia käytettiin 5 567 tunnissa, ja loput 626 (nämä 312 mukaan lukien) laskettiin varaketjulla. Syynä oli puuttuva mallipiste tai puuttuva tienpinnan mittaus.
- **Vaihtoehdot:** a) tienpintamalli vain kuurakertymään ja kuura-osaan, b) tienpintamalli koko indeksiin.
- **Kuurakertymä +6 h** (ennuste vs. aseman mitattu): nykyinen ennustaa keskimäärin 0,70 °C·h, kun mitattu on 0,32 °C·h. Uudella tienpinnalla ennuste on 0,16 °C·h, eli nyt ennuste jää alakanttiin. Kuuratunneilla tienpinnan virhe on −1,03 °C → 0,00 °C. Vähintään 4 °C·h:n ennusteita oli 365, nyt 82. Turhat 258 → 23, ohi 66 → 114.
- **Indeksi ≥ 50 -tunnit syittäin** (nykyinen / a / b):

| Ennuste | kuura | märkä tie jäätyy | muut |
|---|---|---|---|
| +2 h | 88 / 60 / 60 | 83 / 83 / 51 | 175 / 175 / 177 |
| +6 h | 293 / 78 / 78 | 88 / 96 / 28 | 277 / 282 / 307 |
| +12 h | 378 / 72 / 72 | 92 / 95 / 25 | 384 / 461 / 459 |

  Kun kuura-syy poistuu, osa tunneista näkyy seuraavan syyn alla (yleensä Digitraffic), siksi "muut" kasvaa.
- **Olosuhdetotuus** (kuurakertymä ≥ 4 °C·h, mitattu liukas tai märkä tie pakkasella), osui / ohi / turha:

| Ennuste | nykyinen | a | b |
|---|---|---|---|
| +2 h | 170 / 120 / 176 | 160 / 130 / 158 | 162 / 128 / 126 |
| +6 h | 218 / 72 / 415 | 169 / 121 / 271 | 173 / 117 / 224 |
| +12 h | 244 / 46 / 558 | 196 / 94 / 421 | 191 / 99 / 354 |

- **Kitkatotuus** (kitka < 0,6): jaksolla oli vain 12 liukasta kohdetuntia, ja ne osuivat kaikilla vaihtoehdoilla (+6 h a ja b: 11/12). Turhat:
  - +2 h: 270 / 245 / 221
  - +6 h: 501 / 347 / 310
  - +12 h: 634 / 478 / 418
- **Varjokomento ja puhelin öittäin** (2.–25.11.): toimenpideöitä 12 / 12 / 11 ja Liukkausriski-ilmoituksia 12 / 12 / 11.
  - Toimenpidetunteja oli vähemmän öinä 3.11. (5 → 4), 8.11. (4 → 1), 14.11. (8 → 6) ja b:llä 19.11. (6 → 4).
  - 11.11. b ei tehnyt toimenpidettä eikä ilmoitusta (nykyinen: 1 tunti, ilmoitus klo 00.09).
  - Ilmoitus siirtyi myöhemmäksi 6.11. (22.07 → 23.09) ja 8.11. (00.09 → 01.08).
  - Muuten yöt pysyivät samoina, koska varjokomento ei jo nyt tee toimenpidettä pelkästä ennustetusta kuurasta ennen kuin kuuraa on alkanut kertyä.
- **Tulkinta säätökierrokselle:** tienpintamalli poistaa kuuran yliennusteen. Turhat kuurahälytykset vähenevät noin 70–80 %, mutta kertymä jää nyt mitattua pienemmäksi, ja olosuhteen osumia menetetään +6 h:lla 49 (a) tai 45 (b). Ratkaistavaksi jää, otetaanko käyttöön a vai b, ja tarvitaanko kuuran rajaan (4 °C·h) tai kertymään pieni lisä.
- **Perutaan:** variantti ei ole käytössä. Kokonaan poistettuna saannot.js:stä lähtevät `TM_MAX_AGE`, `tmAt`, `trF` ja `trK` (slipRisk), ja niiden tilalle palaa `tr`.

## 25.11.2026: Keskitytään olennaiseen – kitka ratkaisee, vajaat asemat lainaavat, vähemmän ilmoituksia ja suolanauha lyhyeksi (vh1, vh2: säännöt v23; np2, sn1: ei sääntömuutos)
Samulin päätökset 25.11. Klo 07.07 Tilanne-välilehti näytti KIIREELLISTÄ "Asemat hälyttävät nyt" kuudesta asemasta. Viisi niistä antoi Sade-varoituksen heikosta lumikuurosta, vaikka kitka oli 0,82. Vuosaari (ei kitka-anturia) antoi Häly-varoituksen, ja sen indeksi oli 90 ("märkä tie jäätyy") pelkästään oman "kostea"-tilan takia. Itäsalmessa (3,9 km) ei ollut vettä. Tiesää-arkiston (12.10.–24.11., koko maa, tie enintään +1 °C) mukaan tie liukastui 2 tunnin sisällä varoituksen jälkeen 1–14 %:ssa ja tilan "liukas" jälkeen 7,7 %:ssa tapauksista, kun kitka oli vielä hyvä.

- **Havaittu liukkaus = mitattu kitka (vh1, vh2):** asema "mittaa liukasta" vain, kun kitka on alle 0,6 (kaistojen pienin) ja tie on enintään +1 °C. Aseman varoitukset (Varo, Häly, Kuura, Sade) ja tienpinnan tila eivät enää vaikuta. Sääntö koskee korttia "Asemat hälyttävät nyt", liukkausindeksiä, varjokomentoa, puhelinta, keruuta ja Tiesää-arkiston jälkitarkistusta.
- **Lunta tai jäätä anturilla, mutta kitka hyvä (vh2):** kun anturilla on jäätä tai lunta vähintään 0,05 mm, kitka on vähintään 0,6 ja tie enintään +1 °C, indeksi on 30 eli seuranta 2 tunnin ajan. Syynä lukee "lunta/jäätä anturilla, kitka vielä hyvä". Tämä ei tee KIIREELLISTÄ.
- **Vajaat asemat lainaavat (vh2):** täydellä asemalla on vesi- ja kitka-anturi, ja lukema on enintään 2 tuntia vanha. Vajaasta asemasta käytetään omina vain tienpinnan lämpöä, ilman lämpöä, kastepistettä, suolaa ja jäätymispistettä. Vesi, tienpinnan tila, jää, lumi, kitka ja varoitus tulevat lähimmältä täydeltä asemalta enintään 10 km päästä. Niitä käyttävät havaittu liukkaus, märkä tie jäätyy (vr1) ja Digitrafficin rajaus kuivalle tielle (dk1). Tähän yhdistyy myös dk2:n lähin vesianturi. Vantaalla Porttipuisto lainaa Jakomäeltä (2,9 km), Vuosaari Itäsalmelta (3,9 km) ja Brobölentie Sipoonlahdelta (9,9 km). Jos täyttä asemaa ei ole 10 km sisällä, havaittua liukkautta ei tule ja märkä tie lasketaan vain ennustetusta sateesta.
- **Kortti ja Miksi?:** "Asemat hälyttävät nyt" näyttää esim. "Tie 3 Pirkkola: tie −0,4 °C, kitka 0,52". Vajaalla asemalla se näyttää esim. "Tie 103 Vuosaari eteläinen: lähimmän kitka-anturin mukaan (Itäsalmi 3,9 km) kitka 0,52, oma tie −0,4 °C". Päätöslaatikon Miksi?-kohdassa on rivi "Asemat ilman vesi- tai kitka-anturia: Tie 103 Vuosaari eteläinen: vesi ja kitka aseman Itäsalmi mukaan (3,9 km); …". Kortti ei enää syty aseman omasta märkä- tai kuurapäätelmästä; märän tien jäätyminen ja kuura ovat edelleen indeksin ennusteosissa. Varoitukset ja vajaiden asemien omat mittaukset näkyvät Tiesääasemat-välilehdellä ja kartan asemamerkissä.
- **Puhelin (np2):** vuorokaudessa (klo 08–08) lähtee enintään yksi "Liukkausriski" ja yksi "Asema mittaa liukasta". Jälkimmäiseen tulevat kaikki sillä hetkellä liukkaat tiet. "Päivitys"- ja "Liukkausriski poistui" -ilmoitukset on poistettu. Ennallaan: 10 tunnin ikkuna ja hiljaiset tunnit (tl2), kenttävahti ja keruun vahti, lähetyshistoria (notify.sent) ja Jälkiselvityksen puhelinrivi.
- **Suolanauha (sn1):** tien suolarivi näkyy vain, kun tiellä on toimenpide- tai seurantariski (indeksi vähintään 30) 10 tunnin ikkunassa ja suola loppuu ikkunan aikana tai on jo loppunut, esim. "Suola loppuu tieltä 3 klo 04.00" tai "Tieltä 3 suola loppunut (arvio klo 04.00)". Muuten nauhaa ei näytetä. "Merkitse suola" jää pieneksi linkiksi.
- **Ei muuttunut:** totuusmääritelmät, eli aamuvertailun "mitattu liukas" ja oppiminen (`obsSlippery`), Päivystyskirja ja jälkitarkistuksen kitkatotuus. Huom: aamuvertailu ja Päivystyskirja (`sensor_slip`) käyttävät edelleen aseman Häly-varoitusta ja keliä. Ennallaan ovat myös ennusteosat (märkä tie jäätyy, kuura, lumisade, jäätävä sade, Digitraffic), 10 tunnin ikkuna sekä Varjokomento-osio ja Jälkiselvitys.
- **Vaikutus Vantaalla:**
  - Keruun rivit 16.11. klo 14 – 25.11. klo 07: kortti oli päällä noin 66 tuntia, uudella säännöllä havaittua liukkautta on 15 tuntia (kitka alle 0,6 kylmällä tiellä 8 tuntia omilla asemilla).
  - Sääntötesti, 6 arkistopäivää: muutoksia vain vajailla asemilla. 70 hälytystuntia jäi pois (Brobölentie ja Porttipuisto, märkä tie jäätyy oman kelin takia), uusia ei tullut.
- **Vaikutus koko maassa** (kitkatotuus, samat päivät 12.10.–22.11.):
  - +2 h: turhat 25 718 → 24 003 (−6,7 %), osumat 11 109 → 10 845 (−2,4 %).
  - +6 h: turhat 36 219 → 35 919 (−0,8 %), osumat 10 853 → 10 814 (−0,4 %).
  - +12 h: lähes ennallaan.
- **Testit:**
  - 25.11. klo 07: KIIREELLISTÄ ei tule; Vuosaaren havaittu liukkaus ja indeksi ovat 0 (ennen 100).
  - Lumiyö 22.–23.11.: toimenpide-ehdotus pysyy koko yön. Mitattu liukas alkaa nyt klo 03 (kitka), ei enää 22.17 (Itäsalmen keli).
  - Yö 23.–24.11.: havaittua liukkautta 0 tuntia.
  - Puhelin 1.–25.11. uudelleen ajettuna (tunnin välein Tiesää-arkiston syötteillä): ennen 40, nyt 14 (Liukkausriski 12, Asema mittaa liukasta 2). Todellisuudessa lähti 62.
- **Perutaan:**
  - saannot.js: `RULES_VERSION = 'v22'`; `fullObs`, `slipObs`, `isFull` ja `obsLow` (slipRisk ja slipSeriesCore) pois.
  - Kutsujat takaisin omiin mittauksiin: `slipNow = obsSlippery(...)` ja `obsW = nearWater(...)`. Kutsujat ovat laskenta.html (`stationSlipSeries`), collect.mjs (asemarivit), Tiesää-arkiston retro.mjs (`fullAt` pois, entinen haara jää) ja testit/saannot.test.mjs (haara `R.fullObs` pois). Lopuksi `node testit/saannot.test.mjs --paivita`.
  - Kortti E (laskenta.html, tunnus vh1): edellinen versio, jossa `warnOn` ja `icy`.
  - np2 (collect.mjs `notifyPlan`): kohdat 1–2 tl2-versioon.
  - sn1 (laskenta.html `renderSaltStrip`): st1-versioon.

## 24.11.2026: Tilanne keskittyy seuraaviin 10 tuntiin, yksi taso ja Digitrafficin ajokeli pois (tl2, ei sääntömuutos)
Samulin päätös 24.11.: "Ei ole pahitteeksi jos jokin menee läpi mutta ei voi näin paljon turhaa olla." 24.11. iltapäivällä yläreunassa luki VALMISTAUDU – "Huono ajokeli ennusteessa" (Digitrafficin ajokeli: sohjoa, kova tuuli), vaikka liukkausriski oli vain seuranta, ja ruudut katsoivat sekaisin 12 ja 24 tuntia eteenpäin.

- **Digitrafficin ajokeli on poistettu:** kortti "Huono ajokeli ennusteessa", ruutu "Ajokeli 12 h" ja kartan valinta "Ajokeli 12 h". Kartalla tiet väritetään aina alimman tienpinnan mukaan. Digitrafficin tienpinta- ja keliennuste liukkausindeksissä on ennallaan.
- **Seuraavat 10 tuntia:** päätöslaatikko, Toimenpidetarve-kortit ja ruudut katsovat vain nyt…+10 h. Jos jokin kortti nousisi toimenpidetasolle vasta 10–24 tunnin päästä, päätöslaatikon alle tulee yksi rivi, esim. "Myöhemmin: Liukkaudentorjunta klo 05 (Tie 3 …)". Liukkausennuste-, Tiesääasemat- ja muut välilehdet näyttävät edelleen pidemmälle.
- **Yksi taso:** yläreunan taso tulee vain toimenpidekorteista (liukkaus, Asemat hälyttävät nyt, auraus ja lumi, Tiedot puuttuvat). Muut kortit (esim. "Tienpinta jäähtyy nopeasti") näkyvät Toimenpidetarve-osiossa. Kun mitään ei tarvita, päätöslaatikossa lukee "Ei toimenpidetarvetta – seuraavat 10 h".
- **Vähemmän tekstiä:** rivi "Varjokomento ehdottaa…" poistui päätöslaatikosta (vertailu näkyy Varjokomento-osiossa). Jos puhelimeen on lähtenyt toimenpideilmoitus ja sivun taso on eri, se kerrotaan päätöslaatikon Miksi?-kohdassa. Selitykset tekemättä jättämisestä (jäätävä sade, Digitraffic kuivalla tiellä, vain Digitraffic ennustaa jäätä) ovat kortin tai päätöslaatikon Miksi?-kohdassa. "Ei muita ehdotuksia" -teksti poistui.
- **Ruudut:** "Tie alin 10 h" (mitattu nyt tai ennuste, kumpi alempi), "Liukkausriski 10 h" ja "Sade 10 h" (lumi senttimetreinä, muuten millimetreinä).
- **Puhelin:** "Liukkausriski: toimenpide" lähtee vasta, kun aikaraja on 10 tunnin sisällä. Sama tilanne ei enää ilmoitu uudelleen saman yön aikana (ennen tila vanheni 6 tuntia aikarajan jälkeen, ja 23.–24.11. toimenpide ilmoitettiin klo 13.18, 22.18 ja 05.19). Ikkunan ulkopuolella jo olleet tiet eivät tee päivitystä, kun ne tulevat ikkunaan. Hiljaiset tunnit, "Asema mittaa liukasta" ja "Riski poistui" ennallaan.
- **Sivun päätös** (sivupaatos.json, klo 18 ja 22) lasketaan 10 tunnin ikkunalla ja merkitään win: 10.
- **Ei muuttunut:** varjokomento (ikkuna, yöehdotukset klo 18/22/00/02, aamuvertailu), Jälkiselvitys, Naapuriurakat, liukkausindeksi (sääntötesti 0 muutosta) ja "Asemat hälyttävät nyt".
- **Perutaan:** laskenta.html, tunnus tl2: `computeActions` takaisin yhdeksi 24 tunnin laskennaksi (`actionsFor`, `laterLine` ja `TL_WIN` pois), kortti G "Huono ajokeli ennusteessa" ja `OVERALL` takaisin, `renderSummary`, `renderActions`/`topCard`/`phoneLine`, `renderStatusLine` ja `pdDiff` edellisestä versiosta, kartan ajokelivalinta takaisin; collect.mjs `notifyPlan`: `NT_WIN`-rajaus, `allRoads` ja yön tarkistus (`P0.night`) pois.

## 24.11.2026: Asemat ilman vesianturia käyttävät lähintä vesianturia (dk2, säännöt v22)
Samulin päätös 24.11. Digitrafficin rajaus kuivalle tielle (dk1) ei toiminut asemilla, joilla ei ole vesianturia. Siksi esimerkiksi tie 103 (Vuosaari) jäi toimenpiteeseen pelkän Digitrafficin ennusteen takia, vaikka muut tiet laskivat seurantaan.

- **Uusi sääntö:** kun asemalla ei ole vesianturia, kuivuuden (vettä alle 0,1 mm, ei lunta eikä jäätä) ratkaisee lähin vesianturin asema enintään 10 km päässä. Muut dk1-ehdot pysyvät: ei sadetta Ilmatieteen laitoksen eikä Digitrafficin ennusteessa.
- **Vantaalla:** Porttipuisto → Jakomäki (2,9 km), Vuosaari → Itäsalmi (3,9 km), Brobölentie → Sipoonlahti (9,9 km). Koko Suomen jälkitarkistuksessa haetaan lähin vesianturi kaikista arkiston asemista, joten Brobölentien naapuri on siellä Box (Porvoo).
- **Ei muuttunut:** märkä tie jäätyy (vr1) lasketaan edelleen aseman omasta kelistä, joten vesianturiton asema voi yhä hälyttää märästä tiestä. Asemat, joilla on oma vesianturi, eivät muuttuneet.
- **Kortin rivi** kertoo, minkä aseman mukaan kuivuus on arvioitu, esim. "lähimmän vesianturin mukaan tie 103: Itäsalmi 3,9 km".
- **Vaikutus Vantaalla** (sääntötesti, 6 arkistopäivää): 74 Digitraffic-hälytystuntia jäi pois (Porttipuisto 41, Brobölentie 33), ei uusia. Näillä asemilla ei ole kitka-anturia, joten kitkavertailua ei voi tehdä.
- **Yöt:** 23.–24.11. Porttipuisto laskee seurantaan koko yön, Brobölentie klo 22 alkaen; Brobölentie pysyy klo 02 jälkeen toimenpiteessä märän tien takia. Lumiyönä 22.–23.11. mikään ei muuttunut. Tänään klo 13.16 ajettuna urakan taso laskee toimenpiteestä seurantaan (tie 103 Itäsalmen mukaan).
- **Perutaan:** saannot.js: `RULES_VERSION = 'v21'` ja `nearWater` palauttamaan oma `obsW` (tai kutsujat antamaan vain oman aseman lukemat: collect.mjs `obsW`, laskenta.html `stationSlipSeries`, Tiesää-arkiston retro.mjs `obsWAt`). Lopuksi `node testit/saannot.test.mjs --paivita`.

## 24.11.2026: Ohut vesikalvo ja Digitrafficin jääennuste kuivalle tielle eivät enää hälytä (vr1 ja dk1, säännöt v21)
Samulin päätökset 24.11. Tiesää-arkiston mukaan (1.10.–21.11., koko maa, liukas = kitka alle 0,6 ja tie enintään +1 °C) ohut vesikalvo ilman sadetta liukastui harvoin: alle 0,1 mm 1–2 %, 0,1–0,2 mm 5–9 % ja 0,2–0,5 mm 10–12 % tapauksista 6 tunnin sisällä. Kun Digitraffic ennusti liukasta kuivalle tielle ilman sadetta, tie liukastui 8 tunnin sisällä 2,5–5 %:ssa tapauksista (sade-ennusteen kanssa 51 %). Yönä 23.–24.11. tiellä oli vettä 0,07–0,12 mm, ei satanut ja kitka pysyi 0,77–0,81:ssä, mutta indeksi oli koko yön 85–93.

- **Märkä tie jäätyy (vr1):** kun asemalla on vesianturi, tien märkyys mittaushetkellä riippuu vesikalvon paksuudesta: alle 0,1 mm 0,2, 0,1–0,2 mm 0,5, vähintään 0,2 mm täysi (ennen täysi aina, kun vettä oli yli 0,03 mm tai keli märkä). Ennustettu sade kastelee tien edelleen kokonaan.
- **Digitraffic kuivalle tielle (dk1):** Digitrafficin syy (jää/kuura, lumi/sohjo, jäätävä sade) on enintään 30 eli seuranta, kun vesianturin mukaan tiellä on vettä alle 0,1 mm, anturilla ei ole lunta eikä jäätä, Ilmatieteen laitos ei ennusta sadetta nykyhetkestä kyseiseen tuntiin asti ja Digitrafficin oma sade-ennuste on poutaa. Jos sadetta ennustetaan, rajaus poistuu siitä tunnista alkaen.
- **Rivi kortissa:** kun rajaus laskee tason, Tilanne-välilehden korttiin (samaan kohtaan kuin "Vain Digitraffic ennustaa jäätä") tulee esim. "Digitraffic ennustaa liukasta teille 3, 4, 7, 45, 50, jotka ovat nyt kuivia (vettä alle 0,1 mm), eikä sadetta ennusteta – tällaisissa tilanteissa tie on liukastunut noin 3–5 %:ssa. Taso rajattu seurantaan; jos sadetta tulee, taso nousee."
- **Ei muuttunut:** asemat ilman vesianturia (esim. Porttipuisto ja Brobölentie), lumi tai jää anturilla, oma kuura-arvio, mitattu liukkaus ja "Asemat hälyttävät nyt", jäätävä sade (js1), lumisade (ls1) ja "Vain Digitraffic ennustaa jäätä" (dt-ero).
- **Vaikutus Vantaalla** (sääntötesti, 6 arkistopäivää, 12 asemaa): 439 hälytystuntia jäi pois (Digitraffic 385, märkä tie jäätyy 54), ei uusia. Yhdelläkään niistä kitka ei näyttänyt liukasta.
- **Vaikutus koko maassa** (12.10.–22.11., kitkatotuus, +6 h): turhat 40 334 → 36 370 (−10 %), osumat 10 911 → 10 854 (−0,5 %). +2 h turhat −20 %.
- **Yöt:** 23.–24.11. vesianturin asemat putoavat seurantaan (indeksi 30), mutta Porttipuisto ja Brobölentie (ei vesianturia) pitävät tason toimenpiteenä. Lumiyönä 22.–23.11. taso pysyy toimenpiteenä kaikilla asemilla, eikä mikään muutu klo 02 jälkeen (liukastui klo 03–05).
- **Perutaan:** saannot.js: `wetObs` palauttamaan 1 (`wGrade` pois), slipSeriesCoresta dk1-ehto pois (`DK_CAP`) ja `RULES_VERSION = 'v20'`; laskenta.html: `dk1Rivi` pois (tunnus dk1). Keruun ja jälkitarkistuksen `obsW`-syöte voi jäädä. Lopuksi `node testit/saannot.test.mjs --paivita`.

## 22.11.2026: Lumisateen vaikutus liukkausindeksiin tienpinnan mukaan (ls1, säännöt v20)
Samulin päätös 22.11. Ennen lumisade antoi täyden indeksin aina, kun tienpinta oli enintään +2 °C. Esimerkiksi 22.11. klo 23 tie oli noin 0 °C, märkä ja suolattu ja kitka 0,7–0,8, mutta indeksi oli 80–100. Tiesää-arkiston mukaan (1.10.–21.11., 14 625 lumi- tai räntätuntia 300 asemalta, ilma 0…+1 °C) tie oli liukas 2 tunnin sisällä tienpinnan yli +0,5 °C ollessa 6–12 %:ssa, 0…+0,5 °C noin 20 %:ssa, −0,5…0 °C noin 50 %:ssa ja alle −1 °C 60–90 %:ssa tunneista.

- **Uusi paino** lumisadeosalle saman tunnin tienpinnan mukaan: enintään −1 °C 1 (ennallaan), −1…0 °C 0,7, 0…+1 °C 0,3, yli +1 °C 0,1. Kaava muuten ennallaan (0,4 + lumisade / 0,6, enintään 1, kerrottuna painolla), syyn nimi ennallaan ("lumi / sohjo" tie yli +0,5 °C, muuten "lumisade").
- **Ei muuttunut:** mitattu liukkaus ja "Asemat hälyttävät nyt", jäätävä sade, märkä tie jäätyy, kuura, Digitrafficin lumi/sohjo, RoadSurfin lumivarasto, suolan käsittely (suola ei rajaa lumisadetta), lumikertymä, Lumityövalmius, 2 cm:n aurausraja ja Auraus-kortti.
- **Vaikutus Vantaalla** (sääntötesti, 6 arkistopäivää, 12 asemaa): 151 lumisadehälytystuntia jäi pois, kaikki 13.11. (eniten Jakomäki 25, Porttipuisto 24, Suutarila 21 + 21). Yhdelläkään niistä kitka ei näyttänyt liukasta. Uusia hälytyksiä ei tullut.
- **Vaikutus koko maassa** (12.10.–20.11., kitkatotuus, +6 h): turhat hälytykset 37 550 → 35 159 (−6 %), osumat 6 909 → 6 782 (−2 %). Lumisade syynä: ennen 1 952 osumaa ja 3 304 turhaa (lisäksi "lumi / sohjo" 106 ja 2 174), nyt 1 249 ja 947. Uusimaa: osumat 19 → 16, turhat 2 940 → 2 873.
- **Yö 22.–23.11. uusilla säännöillä** (jälkikäteen laskettuna, klo 23): lumisadeosa +2 h 24–63 (tie +0,1…−0,5 °C), +6 h 67–98 (tie −0,7…−1,3 °C). Indeksi jää silti monella asemalla 70:een tai yli, koska märkä tie jäätyy, Digitrafficin ennuste tai kuura nostaa sitä.
- **Perutaan:** saannot.js: `snowW = tr => tr <= 2 ? 1 : 0.6` ja `RULES_VERSION = 'v19'`; laskenta.html: indeksin selitysteksti (tunnus v20/ls1). Lopuksi `node testit/saannot.test.mjs --paivita`.

## 22.11.2026: Yön kelaus kattaa koko vuorokauden klo 08–08 (rp6, ei sääntömuutos)
Samulin päätös 22.11. Jälkiselvityksen Yön kelaus näyttää nyt koko vuorokauden klo 08 – seuraava klo 08 (Suomen aikaa, kesäaika huomioiden). Yö klo 18–08 on aikajanan loppuosa kuten ennen.

- **Valinta:** "Vuorokausi", 21 viimeisintä, esim. "pe 20.11. klo 08 – la 21.11. klo 08". Kesken olevan vuorokauden voi valita.
- **Aikajana:** 30 minuutin askelin, 49 kohtaa. Kellonajat näkyvät 2 tunnin välein, puhelimella 3 tunnin välein. Toisto, « » ja avainhetket toimivat kuten ennen.
- **Päivälläkin samat tiedot:** mittaukset, sivun indeksi ja syy, kartta, tehdyt työt, kamerakuvat ja asemakaavio. Tehdyt työt haetaan koko vuorokaudelta ja 6 tuntia sitä ennen.
- **Yöhön sidotut asiat ennallaan:** sivun ehdotukset (klo 18, 22, 00, 02), aikarajat, aamuvertailu ja "Ehdotus ja toteuma tie kerrallaan" koskevat yötä. Päivällä tehdyt suolaukset näkyvät töinä ja tiivistelmässä ilman ehdotusta.
- **Tiivistelmä ja yhteenveto** kattavat koko vuorokauden: suolaukset, auraukset ja hiekoitukset urakan teillä (ajojen määrä ja alku), kylmin tie, liukas keli ja puhelinilmoitukset.
- **Oletuskohta:** ensimmäinen liukas keli, muuten vuorokauden kylmin hetki. Kohta valitaan vasta, kun asemat ovat latautuneet (ennen kelaus saattoi avautua alkuun, jos asemat latautuivat hitaasti).
- **Huom:** Digitraffic säilyttää tehtyjä töitä vain noin kaksi vuorokautta, joten vanhemmille vuorokausille töitä ei näy (kuten ennenkin).
- **Perutaan:** laskenta.html, tunnus rp6: rpNights-funktiossa `from` takaisin klo 18 (`helMs(y, m, d, 18)`), toteumahaku yhdeksi hauksi `fetchRoutes(n.from - 6*36e5, …)`, rpPlanissa `n.yo` takaisin `n.from`, tiivistelmän työrivi pois, liukusäätimen `max` 28 ja otsikkotekstit "Yö".

## 20.11.2026: Sivu kertoo, kun vain Digitraffic ennustaa jäätä (dt-ero, ei sääntömuutos)
Samulin päätös 20.11. Vantaan asemilla 2.–20.11. Digitrafficin tienpintaennuste on öisin noin 0,8 °C muita kylmempi, ja lauhoina öinä se tekee turhia hälytyksiä (esim. 20.11.). Kylminä öinä se on kuitenkin löytänyt jäätymisen muita paremmin (96 % jäätymistunneista, oma tienpintamalli 65–74 %). Siksi hälytystasoa ei muuteta, vaan erimielisyys näytetään.

- **Milloin rivi tulee:** varjokomennon toimenpiteen tai seurannan syy on Digitrafficin ennuste (tiesääennuste tai Digitrafficin liukkausvaroitus), ja tien kaikilla toimenpiteen asemilla oma tienpintamalli ja RoadSurf ennustavat alimmaksi tienpinnaksi yli +1,0 °C samalla aikavälillä (nyt → aamu). Jos asemalta on vain toinen ennuste, käytetään sitä. Jos kumpaakaan ei ole, tie ei tule riville.
- **Missä:** Tilanne-välilehden toimenpidekortissa, jonka syy on Digitraffic (liukkaudentorjunnan kortti, tai "Jäätävä sade", kun se tulee Digitrafficin merkinnästä). Jos sellaista korttia ei ole, rivi näkyy tekstinä korttien alla.
- **Esimerkki 20.11. klo 18.17 (Suomen aikaa) tilanteesta:** "Vain Digitraffic ennustaa jäätä teillä 7, 45: oma tienpintamalli alin +1,5…+2,1 °C, RoadSurf +1,4…+2,4 °C." Tiet 3, 4, 50 ja 148 eivät tulleet riville, koska jollain niiden asemalla toinen ennuste oli enintään +1,0 °C (esim. Vantaankoski RoadSurf +0,9 °C).
- **Ei muuttunut:** toimenpidetaso, liukkausindeksi, varjokomento, puhelinilmoitukset ja jälkitarkistus. Sääntötesti: 0 muutosta (säännöt v19).
- **Perutaan:** laskenta.html: renderActions-rivillä `dtEroKorttiin(computeActions())` takaisin `computeActions()` ja lohko `// ===== dt-ero` … `// ===== /dt-ero` pois (tunnus dt-ero); `src`-merkinnät korteissa voivat jäädä.

## 20.11.2026: Jäätävä sade vasta, kun tienpinta on alle −1,0 °C (js1, säännöt v19)
Samulin päätös 20.11. Jäätävästä sateesta varoitetaan vain, kun tienpinta on alle −1,0 °C. Ennen raja oli liukkausindeksissä +0,5 °C ja toimenpidekortissa 0 °C, ja Digitrafficin jäätävän sateen merkintä teki kortin tienpinnasta riippumatta.

- **Toimenpidekortti "Jäätävä sade"** tulee vain, kun samalla ennustetunnilla on vesisade ja sivun tienpintaennuste on alle −1,0 °C.
- **Digitrafficin jäätävän sateen merkintä** tekee kortin vain, jos sivun korjattu tienpintaennuste on samalla tunnilla alle −1,0 °C. Muuten merkintä näkyy toimenpidekorttien alla tekstirivinä ilman korttia ja ilman toimenpidettä.
- **Liukkausindeksi** (säännöt v19): sama raja sekä Ilmatieteen laitoksen ennusteen jäätävälle sateelle että Digitrafficin merkinnälle. Indeksi, kortti, puhelinilmoitukset, varjokomento ja koko Suomen jälkitarkistus käyttävät samaa rajaa.
- **Tutkan kortti "Jäätävän sateen riski"** (tutkassa vesisadetta, asemat eivät vielä mittaa sadetta) tulee samoin vain, kun aseman tienpinta on alle −1,0 °C (lisätty samana päivänä, js1b). Ennen raja oli 0 °C.
- **Ei muuttunut:** asemien mittaama liukkaus (jää, kuura, lumi, kitka), "Asemat hälyttävät nyt" -kortti, "Vesisadetta jäiselle tielle" -kortti (asema mittaa vesisadetta, tienpinta enintään 0 °C), märkä tie jäätyy, kuura ja lumi.
- **Vaikutus Vantaalla** (sääntötesti, 6 arkistoitua päivää): 44 hälytystuntia jäi pois, kaikki yöltä 13.–14.11. (eniten Kerava 1005, 10 h). Sinä yönä tienpinta oli alimmillaan −0,2 °C, kitka ei näyttänyt liukasta ja kuittaus oli "kostea". Hälytyksiä ei tullut lisää.
- **Vaikutus koko maassa** (12.10.–18.11., +6 h, kitkatotuus): turhat hälytykset 33 835 → 33 477, osumat 6 095 → 6 069. Jäätävä sade hälytyksen syynä: ennen 145 osumaa ja 1 299 turhaa, nyt 51 ja 107.
- **Perutaan:** saannot.js: FRZ_TR = 0.5, vertailu `x.tr <= FRZ_TR` ja dtValue ilman FRZ-ehtoa (kolmas arvo p[2]), RULES_VERSION = 'v18'. laskenta.html: kortin C ehto takaisin `(r.road ?? r.Temperature) <= 0` ja Digitrafficin merkintä korttiin ilman tienpintaehtoa (tunnus js1); tutkakortissa `riskSt` pois ja `frzSt` takaisin korttiin (tunnus js1b). Lopuksi `node testit/saannot.test.mjs --paivita`.

## 20.11.2026: Tie alin 12 h ja meteogrammi korjatusta ennusteesta, pois käytöstä -asemat ja pienet korjaukset (rt1, rt2, po1, db1, ei sääntömuutos)
Samulin päätökset 20.11. sivun debuggauksen jälkeen. Säännöt (v18), ehdotukset ja puhelinilmoitukset eivät muuttuneet: sääntötestin kaikki 1 512 laskentaa ennallaan.

- **Tie alin 12 h (rt1):** Tilanteen ruutu ja kelikatsauksen "TIE 12 h" näyttävät nyt saman tienpinnan kuin liukkausindeksi ja asemien ennustetaulukko, eli asemiin kiinnitetyn ennusteen opitulla korjauksella. Ennen ruutu näytti korjaamattoman luvun, joten sama tunti saattoi olla ruudussa 0,4 °C ja taulukossa 0,8 °C. Toimenpidekorttien säännöt käyttävät edelleen korjaamatonta ennustetta.
- **Meteogrammi (rt2):** Tiesääasemat-välilehden meteogrammin "Tienpinnan ennuste 12 h" -viiva kulkee nyt samoja lukuja pitkin kuin liukkausindeksi ja ennustetaulukko. Ennen viiva kulki mittauksesta suoraan Digitrafficin raakoihin ennustepisteisiin. Raa'at pisteet näkyvät edelleen onttoina pisteinä, ja 12–48 h arvio malleista jatkuu korjatun viivan lopusta.
- **Pois käytöstä -asemat (po1):** asema, jolta ei ole tullut dataa yli 7 vuorokauteen, näkyy harmaana "pois käytöstä" eikä sitä lasketa viaksi lähdepalkissa, Tiesääasemat-osiossa eikä kelikatsauksessa. Nyt tämä koskee Vuosaaren asemia (tie 103, pohjoinen ja eteläinen): niiltä ei ole tullut yhtään mittausta keruun alun (1.9.) jälkeen, ja Vuosaaren maantietunneli on suljettu. Lähdepalkissa lukee nyt "Asemat 12/12 kunnossa · 2 pois käytöstä", kun ennen se oli aina oranssi "12/14", jolloin uusi vika ei näkynyt. Keruu kirjaa jokaisen aseman viimeisimmän mittauksen (data/index.json, seen). Asema palaa käyttöön heti, kun siltä tulee taas dataa.
- **Pienet korjaukset (db1):** Salon sivu ei enää hae tiedostoja, joita Salolle ei tehdä (RoadSurf ja sivun päätös, turhat 404-virheet). Toimenpidekortin kamerakuvarivin luettelomerkki poistettiin kuvatekstin vierestä. Liukkausennusteen selite kertoo, että raidoitus koskee myös asemia ilman tieennustetta. Ennustetaulukon sade alle 0,05 mm/h näkyy aina "0".
- Perutaan: palautetaan laskentasäilön `laskenta.html` ja `collector/collect.mjs` tätä merkintää edeltävään tilaan (tunnukset rt1, rt2, po1, db1). Kenttä `seen` voi jäädä data/index.json-tiedostoon.

## 17.11.2026: Keli- ja varoitustieto palasi Digitrafficiin (kl2, ei sääntömuutos)
Digitraffic alkoi 16.11. noin klo 11.30–12 lähettää taas vanhaa keli- ja varoitustietoa (KELI_1, KELI_2, VAROITUS_1, VAROITUS_2), joka oli poissa 6.11. alkaen. Kelikeskus käyttää vanhaa tietoa aina, kun sitä tulee, joten vaihto tapahtui itsestään: keli erottelee taas kuuran, lumen ja jään, ja kostea tie tunnistetaan.

- **Asemat-taulukon selitys** varatiedosta (tienpinnan tila, optinen varoitus) näkyy vain, kun jokin asema käyttää varatietoa, ja kertoo monellako.
- **Varatieto ja Ydintiedot-vahti jäävät käyttöön**, jos tieto katkeaa uudelleen. Keimolan ja Pirkkolan rajaus (v18) ja märän tien hälytys toisesta pakkaslukemasta ovat ennallaan.
- **Huom. vertailuihin:** kelitieto ei ole yhtenäinen. 6.–13.11. keruussa ei ollut keliä ja 13.–16.11. keli tuli tienpinnan tilasta (kuura, lumi ja jää yhtenä luokkana), joten näiden päivien mitattu liukkaus ei vertaudu muihin.

## 16.11.2026: Sivu yhdestä lähteestä ja sääntötesti (sj1, ei sääntömuutos)
Kelisivusta oli kaksi käsin ylläpidettyä kopiota: laskentasivu (yksityinen) ja tämä julkinen sivu. Ne olivat ajautuneet erilleen. Säännöt (v18), ehdotukset ja puhelinilmoitukset eivät muuttuneet: sama laskenta antoi vanhalla ja uudella rakenteella saman tuloksen.

- **Julkinen sivu tehdään laskentasivusta.** Keruu kokoaa `index.html`:n joka ajolla (30 min välein): laskenta ja kommentit jäävät pois, ja koonti pysähtyy, jos tulokseen jäisi sääntöjä. Tiedostoa `index.html` ei enää muokata käsin. Jos koonti epäonnistuu, edellinen sivu jää voimaan.
- **Julkiselle sivulle tuli samalla kolme asiaa, jotka olivat vain laskentasivulla:** kelin varatieto tienpinnan tilasta ja varoitus optisesta anturista (12.11. kelikorjaus; julkisella sivulla keli näkyi vain, kun Digitraffic lähetti vanhan kelitiedon), Asemat-taulukon merkintöjen selitys ja lähdepalkin Ydintiedot-rivi.
- **Säännöt omassa tiedostossaan** (yksityinen säilö, `saannot.js`). Sivu, keruu ja koko Suomen jälkitarkistus lukevat saman tiedoston.
- **Sääntötesti:** kuuden arkistoidun päivän (17.10., 3.11., 6.11., 8.11., 13.11., 15.11.) laskennat Vantaan asemille ajetaan uudelleen aina, kun yksityisen säilön koodia muutetaan. Testi kertoo, montako hälytystä tuli lisää tai jäi pois ja millä asemilla.
- Perutaan: palautetaan `index.html` ja työnkulun `keli-data.yml` vaihe "Julkinen sivu laskentasivusta" tätä merkintää edeltävään tilaan.

## 16.11.2026: Säätökierros 2 – säännöt v18 ja varjokomennon kokeilut (k2)
Samulin päätökset 16.11. ("Tehdään ehdottamasi mukaan", Liukkaussäännöt, kierros 2). Puhelinilmoitukset, sivun päätöslaatikko ja varjokomennon oma ehdotus toimivat kuten ennen; vain kohta 3 muuttaa liukkaussääntöjä.

- **Säännöt v18 (kohta 3):** Keimolan (1041) ja Pirkkolan (1034) tienpinnan tila (keli tilasta) ei enää hälytä liukasta eikä tee tiestä märkää. Keimolan mitattu tienpinta ei ankkuroi liukkausindeksiä eikä kerrytä kuuraa (indeksi lasketaan tiekohdan Digitraffic-havainnosta). Mittaukset näkyvät sivulla edelleen. Koko Suomen jälkitarkistus laskee 60 päivää uudelleen v18:lla.
- **Aamuvertailun totuus (kohta 2):** liukas yö = optinen kitka alle 0,6 kylmällä tiellä vähintään tunnin jollain urakan asemalla (sama kuin koko Suomen vertailussa). Kun Päivystyskirjan kuittaus on viety (viikoittain maanantaisin), kuittaus ratkaisee, myös jälkikäteen. Vanha "olosuhde toteutui" jää rinnalle. Päivystyskirjan "Järjestelmän arvio" käyttää samaa totuutta.
- **Varjot varjokomennossa (kohdat 1, 3c ja 3d):** näkyvät Varjokomento-osion avattavassa osassa, eivät muuta ehdotusta:
  - *Klo 22 rajaus:* toimenpide muuttuu seurannaksi, jos riskin alku on yli 5 h päässä tai alin ennustettu tienpinta yli +2 °C. Uusi tarkistus tallennetaan klo 00 ja 02; jos niissä on toimenpide, varjon lopullinen taso on toimenpide.
  - *Oma tienpintamalli:* sama indeksi Tiesää-arkiston oman tienpintamallin ennusteella (tm/latest.json) Digitraffic + v17 -ennusteen sijaan. v17-korjaus pysyy kelikeskuksessa toistaiseksi.
  - *Kuura opitusta erotuksesta:* kuurasta johtuva toimenpide jää voimaan vain, jos kuurapistemalli (km1, km/latest.json) näkee kuuraavan tilan (erotus tie − kastepiste ≤ +0,3 °C ja tie ≤ +0,5 °C) tarkastelujaksolla.
- **Tulokset:** data/komento.json (history[].tosi, history[].k2, nyt k2) ja data/komennot/YYYY-MM-DD.json (slots 18, 22, 00, 02 ja eval.tosi, eval.k2). Varjokomento-osiossa on taulukko "Totuus: kitka ja kuittaus (v18)" kaikista öistä.
- Ei toteutettu (päätös): tuki20, v16c, kuura ≥ 0,5 ja RoadSurfin kuuramäärä kuuran syyksi.
- Perutaan: säännöt palauttamalla SLIP_EXCL = {} ja RULES_VERSION = 'v17' (laskenta.html, lohko LIUKKAUSSÄÄNNÖT); varjot ja totuus poistamalla tunnuksen k2 muutokset (collect.mjs, index.html, kirja).

## 13.11.2026: Märkä tie hälyttää vasta toisesta pakkaslukemasta, räntä tutkakortissa (mr1, ei sääntömuutos)
Salossa sivu näytti iltapäivällä räntäsateessa "Asemat hälyttävät nyt" -kortin, koska Haukkalan tienpinta kävi yhden mittauksen ajan −0,1 °C:ssa. Seuraavassa mittauksessa tie oli taas +0,2 °C ja kitka hyvä (0,7). Kortti alkoi laueta herkemmin 12.11. kelikorjauksen jälkeen, kun märkä keli saadaan taas tienpinnan tilasta. Liukkausindeksin säännöt (v17) ennallaan.

- **Märkä tie pakkasella** hälyttää nyt, kun tienpinta on alle −0,3 °C tai enintään 0 °C kahdessa peräkkäisessä mittauksessa. Sama ehto on jo aamuvertailun "olosuhde toteutui" -säännössä, ja anturin tarkkuus on noin ±0,2 °C. Kuura-, lumi-, jää- ja varoitushälytykset eivät muuttuneet.
- **Keruu** muistaa jokaisen aseman 4 viimeistä tienpinnan lukemaa (data/index.json), jotta edellinen mittaus on käytettävissä.
- **Tutkan lumikortti:** jos useampi asema mittaa vesisadetta kuin lunta ja ilma on plussalla, kortti on "Räntäsadetta nyt (tutka ja asemat)" (SEURAA). Muuten kortti on ennallaan, mutta siinä näkyy nyt myös, mitä asemat mittaavat maassa. Tutka näki Salossa "kuivaa lunta 100 %", vaikka asemat mittasivat vesisadetta ja räntää.
- Ei muutettu: "Jäätävä sade" ja "Liukkaudentorjunta" tulevat edelleen Digitrafficin tiesääennusteesta sellaisenaan. Salossa ennuste oli 13.11. noin 0,5 °C mittausta kylmempi. Ennusteen korjaus mittauksen mukaan on kierroksen 2 ja tienpintamallin asia.

## 13.11.2026: Tilanne-välilehti tiiviimmäksi (tl1, ei sääntömuutos)
Ensimmäinen ruutu riittää päätökseen, kaikki muu avautuu napista. Mitään ei poistettu, laskentaan ja sääntöihin (v17) ei koskettu. Välilehden korkeus 800 px leveällä näytöllä: noin 2 800 px → 1 400 px (puhelimessa noin 2 000 → 1 600 px).

- **Kelikatsaus** on oletuksena kiinni. "Kopioi teksti" toimii myös kiinni olevasta.
- **Toimenpidekortissa kolme riviä:** merkki ja otsikko, missä · milloin · tarkista klo. Perusteet (ensimmäisenä pakkaselle, peruste, suolaukset, kuuran selitys, asemat ja kamerat) ovat "Miksi?"-napin takana. KIIREELLINEN ja asemien mittaama liukkaus näyttävät perusteet suoraan auki.
- **Ylin ehdotus** näkyy vain päätöslaatikossa, ja sen perusteet ovat siellä "Miksi?"-napin takana. Erillinen "Perustelut ylimpään ehdotukseen" -kortti poistui toistona.
- **Päätöslaatikon varjokomentorivi** lyhyemmäksi, esim. "Varjokomento ehdottaa: ennakkosuolaus ennen klo 15.00", ja Näytä-linkki Varjokomento-osioon. Tiet ja sivun oma taso näkyvät rivin vihjeessä.
- **Viime yö yhtenä yhteenvetona:** alin tienpinta, liukkaus, työt ja naapurit yhdellä rivillä. Liukkaiden asemien ja naapuriurakoiden taulukot (Samuli 9.11.: naapuriurakat pysyvät kelisivulla) ovat avattavina osioina.
- **Varjokomento yhdellä rivillä:** näkyvissä vain ehdotus. Muut urakat vastaavissa oloissa ja aamuvertailu ovat "Näytä ehdotus asemittain…" -osiossa.
- "Ei suolausta 4 h aikana" -listassa sama tie enää kerran, ja kelikatsauksesta jäi pois tyhjä "Keli: ." -osa.
- Avatut osiot pysyvät auki 5 minuutin päivityksissä. Seinänäytöllä kaikkien korttien perusteet ovat auki.
- Perutaan palauttamalla tämän merkinnän muutos (laskenta.html ja index.html, tunnus tl1).

## 12.11.2026: Keli ja varoitus korvaavista antureista (lähdetiedon korjaus, ei sääntömuutos)
Digitraffic lopetti 6.11. klo 12.47 UTC koko maassa anturit KELI_1, KELI_2, VAROITUS_1 ja VAROITUS_2. Sen jälkeen kelikeskuksen keli ja varoitus olivat tyhjiä kaikilla asemilla: liukas tunnistettiin vain kitkasta (Pirkkola, Porttipuisto ja Brobölentie jäivät ilman), märän tien tunnistus puuttui ja kelikatsauksessa luki "Keli: .". Sääntöihin (v17) ei tehty muutoksia.

- **Keli tienpinnan tilasta** (`TIENPINNAN_TILA`, kaikilla Vantaan asemilla): 1 → kuiva, 2/3/10 → märkä, 11 → "Liukas (kuura, lumi tai jää)" (vanha keli 7; kuuraa, lunta ja jäätä ei voi erottaa), 0 → ei tietoa. Kosteaa ei enää tunnisteta erikseen, vaan se näkyy märkänä. Vanha keli-anturi menee edelle, jos se palaa.
- **Varoitus optisesta anturista** (`OPTISEN_ANTURIN_VAROITUS1`: OK, Varo, Häly; noin 250 asemalla). Optisen anturin keliä ei käytetä, koska se poikkeaa usein tienpinnan anturista.
- **Keruu** tallentaa kelin lähteen uuteen sarakkeeseen `ksrc` (`keli` = vanha anturi, `tila` = tienpinnan tila).
- **Kelisivu:** sama muunnos Keli-sarakkeessa, asemakortissa, meteogrammin keliraidassa, kelikatsauksessa ja yön kelauksessa. Asemataulukon alla on selitys merkinnöille a3 ja a4: tienpinta mitataan kaista-anturilla 3 tai 4.
- **Kenttävahti:** puhelinilmoitus, jos tienpinta, kastepiste, keli tai kitka puuttuu kaikilta asemilta yli 2 h, ja toinen ilmoitus, kun tieto palaa. Kelisivun lähteissä on uusi rivi "Ydintiedot", ja se näyttää punaista, jos jokin näistä puuttuu kaikilta asemilta.
- **Koko Suomen jälkitarkistus:** Tiesää-arkisto täydentää kelin ja varoituksen 12.11. klo 14.41 UTC alkaen. Yöt 6.–10.11. lasketaan kerran uudelleen niin, että keli tulee tienpinnan tilasta (varoitusta ei tältä väliltä ole). Koska tila 11 lasketaan liukkaaksi kuten vanha "jää", mitattuja liukkaita tunteja on näinä öinä aiempaa enemmän (esim. 8.11. +6 h osumat 70 → 334). Seurataan, liioitteleeko tila 11 liukkautta kitkaan ja kuittauksiin verrattuna.

## 9.11.2026: Seuranta siirtyi Päivystyskirjaan
Samulin päätös: kelikeskukseen jäävät vain yön työkalut. Jälkiselvitys (yön kelaus) ja naapuriurakat samana yönä pysyvät kelikeskuksessa.

- **Kelikeskus:** Seuranta-välilehti poistettiin. Vanhat osoitteet `#seuranta` ja `#kokeilut` avaavat nyt Tilanteen. Laskenta ja ehdotukset eivät muuttuneet.
- **Päivystyskirja, uusi Seuranta-välilehti**, jossa samat tiedot:
  - *Osuiko tienpintaennuste?* Uusi tapa laskea:
    - mukana vain riskitunnit (mitattu tai ennustettu tienpinta enintään +2 °C)
    - uutena "jäätyminen ennustamatta" (tie mitattiin pakkaselle, ennuste oli plussalla) ja "turha jäätymisennuste"
    - kattavuus (kuinka suurelta osalta yötä on sekä ennuste että mittaus)
    - selkeämmät termit ("1,7 °C liian kylmä" eikä "harha −1,7")
    - asemakortit puhelimelle
  - Rinnalla kelikeskuksen aiempi yöarvio, oman tienpintamallin varjo (tv1), mallivertailu ja säämallien osuvuus.
  - *Osuiko liukkausennuste?* Viikoittainen tuloskortti, keruun koko aineisto ja koko Suomen jälkitarkistus.
  - *Mitä malli on oppinut:* asemakohtaiset tienpintakorjaukset, kylmien öiden korjauksen (v17) kuvaus ja suolauksen suojavaikutus.
- Tiedot tulevat aamun yöpaketin mukana (klo 8.27). Ensimmäinen paketti, jossa ne ovat, on yö 9.–10.11.2026.
