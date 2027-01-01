#!/usr/bin/env bash
# va1 (1.1.2027, Samuli): varavahti omalla palvelimella. Tarkistaa 10 min välein (:01, :11, …), että Keruun ajastin (ajastin.yml) toimii.
#  - Ajastinta ei ole käynnissä eikä jonossa → käynnistetään ja ilmoitetaan.
#  - Ajastin näyttää olevan käynnissä, mutta ei ole käynnistänyt keruuta yli 12 min → palvelin on kaatunut (GitHub huomaa sen vasta noin
#    tunnin kuluttua, 31.12.2026 klo 19.07 → 19.58) → vanha ajo perutaan ensin, ja uusi käynnistetään vasta, kun vanha on päättynyt.
#  - Kaksi ajastinta ei ole käynnissä yhtä aikaa: uusi vain, kun yhtään ajoa ei ole kesken, ja lisäksi ajastin.yml:n concurrency-ryhmä estää sen.
#  - Pohdinta yli 35 min tai keruu yli 45 min vanha → ilmoitus kerran katkoa kohti ja toinen, kun keruu toimii taas (ennen ajastin.yml:ssä, kv1).
# Ajastimen voi pysäyttää tarkoituksella vain poistamalla työnkulun käytöstä (Actions → Keruun ajastin → Disable workflow).
# Testi: python3 vahti/testi.py
SIVU=https://sambbor.github.io/Vantaakeli; HILJAA=720; KESTO=${KESTO:-$((340 * 60))}
ilmoitettu=""; hakuvirhe=0; kaynn_ilm=""; toimittu=0

ilmoita() {   # $1 otsikko, $2 viesti, $3 prioriteetti, $4 tunniste
  echo "::warning::$1: $2"
  [ -n "$NTFY_TOPIC" ] || { echo "NTFY_TOPIC puuttuu – ilmoitusta ei lähetetty"; return 0; }
  jq -n --arg topic "$NTFY_TOPIC" --arg title "$1" --arg message "$2" --argjson priority "$3" --arg tag "$4" --arg click "$SIVU/" \
    '{topic:$topic, title:$title, message:$message, priority:$priority, tags:[$tag], click:$click}' \
    | curl -fsS -m 20 --retry 2 -H 'Content-Type: application/json' -d @- https://ntfy.sh/ >/dev/null || { echo "::warning::Ilmoitus jäi lähettämättä"; return 1; }
}
T_POIKKI="Kelisivun keruu pysähtynyt"; T_TAAS="Kelisivun keruu toimii taas"
muista() {   # varavahdin vaihtuessa: onko tästä katkosta jo ilmoitettu (viimeisin katkoviesti ntfy:n 12 h muistista)
  [ -n "$NTFY_TOPIC" ] || return 0
  local v; v=$(curl -fsS -m 20 "https://ntfy.sh/$NTFY_TOPIC/json?poll=1&since=12h" 2>/dev/null | jq -rs --arg a "$T_POIKKI" --arg b "$T_TAAS" '[.[]|select(.title==$a or .title==$b)]|sort_by(.time)|last|.title // empty' 2>/dev/null)
  if [ "$v" = "$T_POIKKI" ]; then ilmoitettu=1; echo "katkosta on jo ilmoitettu"; fi
}
ajot() { gh api "repos/$GH_REPO/actions/workflows/$1/runs?per_page=20" --jq '.workflow_runs[]|select(.status!="completed")|"\(.id) \(.status)"'; }   # kesken olevat ajot
odota_loppu() {   # $1 ajon id, $2 sekunteja; 0 = ajo on päättynyt
  local i s; for ((i = 0; i < $2; i += 10)); do s=$(gh api "repos/$GH_REPO/actions/runs/$1" --jq .status) && [ "$s" = completed ] && return 0; sleep 10; done; return 1
}
kaynnista() {   # $1 syy
  gh workflow run ajastin.yml --ref main || { echo "::warning::Ajastimen käynnistys epäonnistui, uusi yritys seuraavalla kierroksella"; return 1; }
  toimittu=$(date +%s); echo "ajastin käynnistetty: $1"
  [ -n "$kaynn_ilm" ] || { ilmoita "Keruun ajastin käynnistettiin uudelleen" "$1 Keruu jatkuu noin 10 minuutin sisällä." 3 arrows_counterclockwise && kaynn_ilm=1; }
  return 0
}
ajastin() {
  local nyt tila a id viime ika
  nyt=$(date +%s); [ $((nyt - toimittu)) -lt $HILJAA ] && { echo "ajastin: juuri käynnistetty, odotetaan"; return 0; }
  tila=$(gh api "repos/$GH_REPO/actions/workflows/ajastin.yml" --jq .state) || { echo "::warning::GitHub ei vastaa, ajastinta ei tarkistettu"; return 0; }
  [ "$tila" = active ] || { echo "ajastin on poistettu käytöstä ($tila), ei käynnistetä"; return 0; }
  a=$(ajot ajastin.yml) || { echo "::warning::GitHub ei vastaa, ajastinta ei tarkistettu"; return 0; }
  id=$(awk '$2=="in_progress"{print $1; exit}' <<< "$a")
  if [ -z "$id" ]; then
    [ -n "$a" ] && { echo "ajastin: jonossa"; return 0; }
    sleep 20; a=$(ajot ajastin.yml) || return 0; [ -n "$a" ] && { echo "ajastin: vaihtumassa"; return 0; }   # ketjun vaihtohetki
    kaynnista "Ajastin ei ollut käynnissä."; return 0
  fi
  viime=$(gh api "repos/$GH_REPO/actions/workflows/keli-data.yml/runs?event=workflow_dispatch&per_page=1" --jq '.workflow_runs[0].created_at') && viime=$(date -d "$viime" +%s) || { echo "::warning::GitHub ei vastaa, ajastinta ei tarkistettu"; return 0; }
  ika=$((nyt - viime)); echo "ajastin: käynnissä ($id), viimeisin käynnistys $((ika / 60)) min sitten"
  [ $ika -le $HILJAA ] && { kaynn_ilm=""; return 0; }
  echo "::warning::Ajastin $id ei ole käynnistänyt keruuta $((ika / 60)) min, perutaan"
  gh api -X POST "repos/$GH_REPO/actions/runs/$id/cancel" >/dev/null || true
  if ! odota_loppu "$id" 60; then gh api -X POST "repos/$GH_REPO/actions/runs/$id/force-cancel" >/dev/null || true
    odota_loppu "$id" 120 || { echo "::warning::Vanha ajastin ei päättynyt, uutta ei käynnistetä vielä"; return 0; }; fi
  a=$(ajot ajastin.yml) || return 0
  if [ -n "$a" ]; then toimittu=$(date +%s); echo "ajastin: jonossa ollut ajo jatkaa"   # jonottanut varacron käynnistyy itsestään, toista ei tarvita
    [ -n "$kaynn_ilm" ] || { ilmoita "Keruun ajastin käynnistettiin uudelleen" "Ajastin oli jumissa $((ika / 60)) min. Keruu jatkuu noin 10 minuutin sisällä." 3 arrows_counterclockwise && kaynn_ilm=1; }
  else kaynnista "Ajastin oli jumissa $((ika / 60)) min."; fi
}
ika() {   # minuutteja julkaistun tiedoston aikaleimasta ($1 tiedosto, $2 jq-kenttä); tyhjä, jos ei saatu
  local t; t=$(curl -fsS -m 20 "$SIVU/data/$1?v=$(date +%s)" | jq -r "$2 // empty" 2>/dev/null) || return 0
  [ -n "$t" ] && echo $(( ($(date +%s) - $(date -d "$t" +%s)) / 60 ))
}
tiedot() {
  local p k syy=""; p=$(ika pohdinta.json .t); k=$(ika index.json .updated)
  if [ -z "$p" ] || [ -z "$k" ]; then
    hakuvirhe=$((hakuvirhe + 1)); [ "$hakuvirhe" -ge 2 ] || { echo "tiedot: haku epäonnistui"; return 0; }
    syy="Sivun tietoja ei saatu haettua kahdella peräkkäisellä tarkistuksella."
  else
    hakuvirhe=0
    [ "$p" -gt 35 ] && syy="Liukkauslaskenta on $p min vanha (normaalisti enintään 10 min)."
    [ "$k" -gt 45 ] && syy="${syy:+$syy }Viimeisin keruu $k min sitten (normaalisti 30 min välein) – puhelinilmoitukset eivät nyt toimi."
  fi
  echo "tiedot: pohdinta ${p:-?} min, keruu ${k:-?} min${syy:+ – VIKA}"
  local h pr=3; h=$(TZ=Europe/Helsinki date +%H); { [ "$h" -ge 18 ] || [ "$h" -lt 8 ]; } && pr=4
  if [ -n "$syy" ] && [ -z "$ilmoitettu" ]; then
    ilmoita "$T_POIKKI" "$syy Tarkista asemat ja kamerat itse. Actions: https://github.com/$GH_REPO/actions" $pr warning && ilmoitettu=1
  elif [ -z "$syy" ] && [ -n "$ilmoitettu" ]; then
    ilmoita "$T_TAAS" "Laskenta ja keruu ovat taas ajan tasalla." 2 white_check_mark && ilmoitettu=""
  fi
  return 0
}

muista
loppu=$(( $(date +%s) + KESTO ))
while :; do
  echo "$(date -u +%H:%M:%S) tarkistus"; ajastin; tiedot
  nyt=$(date +%s); seuraava=$(( nyt - (nyt - 60) % 600 + 600 ))   # :01, :11, … eli 4 min ajastimen käynnistysten jälkeen
  [ "$seuraava" -gt "$loppu" ] && break
  sleep $(( seuraava - nyt ))
done
