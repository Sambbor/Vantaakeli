#!/usr/bin/env python3
"""va1: varavahdin testi ilman verkkoa. Ajaa oikean vahti/varavahti.sh:n ja ajastin.yml:n skriptin keinotekoisella kellolla; gh, curl, sleep ja
date ovat korvikkeita, jotka lukevat simuloitua GitHubia (concurrency-ryhmä: yksi käynnissä, yksi jonossa).   python3 vahti/testi.py"""
import json, os, re, subprocess, sys, tempfile, datetime as dt
J = os.path.dirname(os.path.abspath(__file__)); MIN = 60; T0 = int(dt.datetime(2026, 12, 31, 16, 58, tzinfo=dt.timezone.utc).timestamp())
iso = (lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))

class Maailma:
    """Ajastin käynnistää keruun :07, :17, … kunnes se kaatuu. tapa 'kaatui' = GitHub näkee ajon heti päättyneeksi, 'jumi' = ajo näkyy käynnissä
    vielä 51 min (kuten 31.12.2026), 'sitkeä' = jumi, jota pelkkä cancel ei lopeta."""
    def __init__(s, d=None):
        s.__dict__.update(d or dict(t=T0, ajot=[], nro=100, keruu=T0 - 60, tiedot=T0 - 60, ntfy=[], loki=[], kaatuu=None, tapa=None, tila='active', gh_poikki=None, sivu_poikki=None, keruu_rikki=None, max_ajastin=0, vv=1, vv_kaynn=0, viive=0))
    def kaynnissa(s): return [a for a in s.ajot if a['s'] == 'in_progress']
    def uusi(s, t):
        s.ajot = [a for a in s.ajot if a['s'] != 'pending']; s.nro += 1; s.ajot.append(dict(id=s.nro, s='pending', c=t, elossa=True, seur=None)); s.jono(t)
    def jono(s, t):
        if not s.kaynnissa():
            for a in s.ajot:
                if a['s'] == 'pending': a['s'] = 'in_progress'; a['alku'] = t; a['seur'] = (t + 15 - 420) // 600 * 600 + 600 + 420; s.loki.append([t, 'ajastin %d käy' % a['id']]); break
        s.max_ajastin = max(s.max_ajastin, len([a for a in s.ajot if a['s'] == 'in_progress' and a['elossa']]), len(s.kaynnissa()))
    def paata(s, a, t): a['s'] = 'completed'; a['elossa'] = False; s.loki.append([t, 'ajastin %d päättyi' % a['id']]); s.jono(t)
    def eteen(s, t2):
        while s.t < t2:
            s.t = min(t2, s.t + 1); t = s.t
            for a in s.kaynnissa():
                if s.kaatuu and t >= s.kaatuu and a['elossa']: a['elossa'] = False; a['kuoli'] = t; s.kaatuu = None; s.loki.append([t, 'KAATUI %d' % a['id']]); s.tapa == 'kaatui' and s.paata(a, t)
                elif a.get('kuoli') and t >= a['kuoli'] + 51 * MIN: s.paata(a, t)
                elif a.get('loppuu') and t >= a['loppuu']: s.paata(a, t)
                elif a['elossa'] and t >= a['seur']: a['seur'] += 600; s.keruu = t; (s.keruu_rikki and s.keruu_rikki[0] <= t < s.keruu_rikki[1]) or setattr(s, 'tiedot', t); s.loki.append([t, 'keruu'])

def korvike(nimi, arg):
    p = os.environ['SIM']; w = Maailma(json.load(open(p))); koodi, ulos = 0, ''; x = ' '.join(arg)
    poikki = lambda v: v and v[0] <= w.t < v[1]
    if nimi == 'sleep': w.eteen(w.t + int(float(arg[0])))
    elif nimi == 'date':
        a = list(arg); r = subprocess.run(['/bin/date'] + (a if '-d' in a else ['-d', '@%d' % w.t] + a), capture_output=True, text=True); ulos, koodi = r.stdout, r.returncode
    elif nimi == 'gh':
        if poikki(w.gh_poikki): koodi = 1
        elif 'workflow run ajastin.yml' in x: w.uusi(w.t)
        elif 'workflow run varavahti.yml' in x: w.vv_kaynn += 1; w.loki.append([w.t, 'varavahti käynnistetty'])
        elif 'workflow run' in x: pass
        else:
            i = re.search(r'runs/(\d+)', x); a = next((a for a in w.ajot if i and a['id'] == int(i[1])), None)
            if 'force-cancel' in x: w.paata(a, w.t)
            elif 'cancel' in x: w.tapa != 'sitkeä' and a.__setitem__('loppuu', w.t + 15)
            else:
                d = a and {'status': a['s']} or ({'workflow_runs': [{'id': a['id'], 'status': a['s']} for a in reversed(w.ajot)]} if 'ajastin.yml/runs' in x else {'workflow_runs': [{'created_at': iso(w.keruu)}]} if 'keli-data.yml/runs' in x
                    else {'workflow_runs': [{'status': 'in_progress'}] * w.vv} if 'varavahti.yml/runs' in x else {'state': w.tila})
                r = subprocess.run(['jq', '-r', arg[arg.index('--jq') + 1]], input=json.dumps(d), capture_output=True, text=True); ulos, koodi = r.stdout, r.returncode
    elif nimi == 'curl':
        if 'poll=1' in x: ulos = ''.join(json.dumps(dict(title=n[1], time=n[0])) + '\n' for n in w.ntfy)
        elif 'ntfy.sh' in x: m = json.load(sys.stdin); w.ntfy.append([w.t, m['title'], m['message']]); w.loki.append([w.t, 'NTFY ' + m['title'] + ': ' + m['message'][:60]])
        elif poikki(w.sivu_poikki): koodi = 22
        else: ulos = json.dumps({'t': iso(w.tiedot), 'updated': iso(w.tiedot)})
    json.dump(w.__dict__, open(p, 'w')); sys.stdout.write(ulos); sys.exit(koodi)

def aja(w, kesto, skripti=None):
    with tempfile.TemporaryDirectory() as d:
        for n in ('gh', 'curl', 'sleep', 'date'):
            open(f'{d}/{n}', 'w').write(f'#!/bin/sh\nexec {sys.executable} {J}/testi.py --korvike {n} "$@"\n'); os.chmod(f'{d}/{n}', 0o755)
        json.dump(w.__dict__, open(f'{d}/sim', 'w'))
        r = subprocess.run(['bash', '-e', '-c', skripti] if skripti else ['bash', '+e', f'{J}/varavahti.sh'], capture_output=True, text=True,
            env={**os.environ, 'PATH': d + ':' + os.environ['PATH'], 'SIM': f'{d}/sim', 'KESTO': str(kesto), 'GH_REPO': 'x/y', 'NTFY_TOPIC': 'testi'})
        return Maailma(json.load(open(f'{d}/sim'))), r

virheet = 0
def ok(nimi, ehto, lisa=''):
    global virheet; virheet += not ehto; print(('ok    ' if ehto else 'VIRHE ') + nimi + (' – ' + lisa if lisa else ''))
def alku(**k): w = Maailma(); w.uusi(w.t); w.__dict__.update(k); return w
otsikot = lambda w: [n[1] for n in w.ntfy]; K, P, O = 'Keruun ajastin käynnistettiin uudelleen', 'Kelisivun keruu pysähtynyt', 'Kelisivun keruu toimii taas'

def kaatuminen():
    for tapa in ('kaatui', 'jumi', 'sitkeä'):
        pahin = kel = 0; m = 0; kaikki = True
        for off in (30, 9 * MIN - 50, 9 * MIN + 30, 13 * MIN - 5, 13 * MIN + 30, 16 * MIN):   # kaatumisen hetki kierroksen eri kohdissa
            w, r = aja(alku(kaatuu=T0 + 60 * MIN + off, tapa=tapa), 130 * MIN); kaatui = next(t for t, x in w.loki if x.startswith('KAATUI')); uusi = [t for t, x in w.loki if re.match(r'ajastin \d+ käy', x) and t > kaatui]
            ker = [t for t, x in w.loki if x == 'keruu']; pahin = max(pahin, uusi[0] - kaatui if uusi else 9e9); kel = max(kel, max(b - a for a, b in zip(ker, ker[1:]))); m = max(m, w.max_ajastin); kaikki &= otsikot(w) == [K] and len(uusi) == 1
        ok(f'ajastin {tapa}: uusi käynnissä enintään 15 min kuluttua', pahin <= 15.5 * MIN, f'pahin {pahin / 60:.1f} min, pisin keruuväli {kel / 60:.0f} min')
        ok(f'ajastin {tapa}: ei koskaan kahta ajastinta, yksi käynnistys ja yksi ilmoitus', m == 1 and kaikki)
def testit():
    w, r = aja(alku(), 340 * MIN); ok('terve ajastin 5 h 40 min: ei käynnistyksiä eikä ilmoituksia', not w.ntfy and w.nro == 101, r.stderr[:200])
    kaatuminen()
    w = alku(kaatuu=T0 + 70 * MIN, tapa='jumi'); w.ajot.append(dict(id=99, s='pending', c=T0, elossa=True, seur=None)); w, r = aja(w, 130 * MIN)
    ok('jonossa ollut varacron jatkaa, toista ei käynnistetä', w.nro == 101 and w.max_ajastin == 1 and otsikot(w) == [K])
    w, r = aja(alku(kaatuu=T0 + 5 * MIN, tapa='kaatui', tila='disabled_manually'), 130 * MIN); ok('käytöstä poistettua ajastinta ei käynnistetä, katkosta yksi ilmoitus', w.nro == 101 and otsikot(w) == [P])
    w, r = aja(alku(keruu_rikki=[T0 + 20 * MIN, T0 + 150 * MIN]), 240 * MIN); ok('keruu epäonnistuu 130 min: yksi ilmoitus ja yksi toipuminen', otsikot(w) == [P, O] and w.nro == 101)
    w = alku(keruu_rikki=[T0 - MIN, T0 + 90 * MIN], tiedot=T0 - 60 * MIN); w.ntfy.append([T0 - 10 * MIN, P, '']); w, r = aja(w, 130 * MIN); ok('varavahdin vaihto katkon aikana: ei toista ilmoitusta samasta katkosta', otsikot(w) == [P, O])
    w, r = aja(alku(gh_poikki=[T0 + 30 * MIN, T0 + 90 * MIN]), 130 * MIN); ok('GitHubin rajapinta poikki: ajastimeen ei kosketa', w.nro == 101 and not w.ntfy)
    w, r = aja(alku(sivu_poikki=[T0 + 30 * MIN, T0 + 90 * MIN]), 130 * MIN); ok('sivu ei vastaa: yksi ilmoitus ja yksi toipuminen', otsikot(w) == [P, O])
    import yaml; s = yaml.safe_load(open(f'{J}/../.github/workflows/ajastin.yml'))['jobs']['ajastin']['steps'][0]['run']
    w, r = aja(Maailma(), 0, s.replace('340*60', '60*60')); ok('ajastin: varavahti käynnissä → ei käynnistystä', w.vv_kaynn == 0 and r.returncode == 0, r.stderr[:200])
    w, r = aja(Maailma({**Maailma().__dict__, 'vv': 0}), 0, s.replace('340*60', '60*60')); ok('ajastin: varavahti puuttuu → käynnistys joka kierroksella, yksi ilmoitus', w.vv_kaynn == 6 and otsikot(w) == ['Kelisivun varavahti ei toimi'] and r.returncode == 0, f'{w.vv_kaynn} käynnistystä')
    print('VIRHEITÄ %d' % virheet if virheet else 'kaikki kunnossa'); sys.exit(virheet > 0)

if __name__ == '__main__': korvike(sys.argv[2], sys.argv[3:]) if sys.argv[1:2] == ['--korvike'] else testit()
