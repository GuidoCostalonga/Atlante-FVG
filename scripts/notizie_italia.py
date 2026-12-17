#!/usr/bin/env python3
"""Notizie (atlantefvg.it/news/): lettura di ARC e ACON da un server in Italia.

I siti della Regione (ARC) e del Consiglio regionale (ACON) non rispondono ai computer fuori Italia, compresi quelli
di GitHub che aggiornano il resto delle notizie. Questo programma gira su un piccolo server in Italia ogni 15 minuti:
legge le fonti di news/fonti-italia.json e pubblica il risultato nel ramo notizie-italia del repository, in un solo
file (italia.json) riscritto a ogni giro, senza storia. La pagina news/ lo unisce alle altre notizie.

Serve un permesso di GitHub («fine-grained token») limitato al repository Atlante-FVG con «Contents: Read and write»,
nella variabile d'ambiente GITHUB_TOKEN. Lo installa scripts/installa_notizie_italia.sh.

Uso: python3 notizie_italia.py            (legge e pubblica)
     python3 notizie_italia.py --prova    (legge e stampa, senza pubblicare)
     python3 notizie_italia.py --prova --salva italia.json   (salva anche una copia locale)
"""
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aggiorna_notizie as an  # noqa: E402  stessa lettura, stesse impronte della raccolta principale

REPO = 'GuidoCostalonga/Atlante-FVG'
RAMO = 'notizie-italia'
FILE = 'italia.json'
QUI = os.path.dirname(os.path.abspath(__file__))
FONTI = os.environ.get('NOTIZIE_FONTI_ITALIA') or os.path.join(QUI, '..', 'news', 'fonti-italia.json')
API = 'https://api.github.com/repos/' + REPO


def github(metodo, percorso, dati=None, token=''):
    req = urllib.request.Request(API + percorso, method=metodo, data=json.dumps(dati).encode() if dati is not None else None,
                                 headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
                                          'User-Agent': an.UA, 'X-GitHub-Api-Version': '2022-11-28'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b'{}')


def precedente():
    url = f'https://raw.githubusercontent.com/{REPO}/{RAMO}/{FILE}?x={int(time.time())}'
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': an.UA}), timeout=30) as r:
            return json.loads(r.read())
    except (urllib.error.URLError, ValueError):
        return {}


def pubblica(contenuto, token):
    """Un solo commit senza storia nel ramo notizie-italia (come i rami notizie-dati e monitor-dati)."""
    blob = github('POST', '/git/blobs', {'content': base64.b64encode(contenuto.encode()).decode(), 'encoding': 'base64'}, token)
    albero = github('POST', '/git/trees', {'tree': [{'path': FILE, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']}]}, token)
    commit = github('POST', '/git/commits', {'message': f'Notizie da server in Italia del {time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())}',
                                             'tree': albero['sha'], 'parents': []}, token)
    try:
        github('PATCH', f'/git/refs/heads/{RAMO}', {'sha': commit['sha'], 'force': True}, token)
    except urllib.error.HTTPError as e:
        if e.code != 422:  # 422: il ramo non esiste ancora
            raise
        github('POST', '/git/refs', {'ref': f'refs/heads/{RAMO}', 'sha': commit['sha']}, token)


def main():
    prova = '--prova' in sys.argv
    token = os.environ.get('GITHUB_TOKEN', '').strip()
    if not prova and not token:
        sys.exit('Manca GITHUB_TOKEN: nessuna pubblicazione.')
    fonti = [f for f in json.load(open(FONTI, encoding='utf-8'))['fonti'] if f.get('attiva', True)]
    prima = precedente()
    archivio = {n['id']: n for n in prima.get('notizie', [])}
    stato = prima.get('stato', {})
    ora = int(time.time() * 1000)
    limite = ora - an.GIORNI * 864e5
    for f in fonti:
        s = stato.get(f['id'], {})
        s['ultimoTentativo'] = ora
        lette, errore = an._prova(an.leggi_fonte, f)
        if errore:
            s['ultimoErrore'] = errore
            print(f"{f['sigla']}: errore, {errore}")
        else:
            nuove = 0
            for n in lette:
                data = min(n['data'] or ora, ora + 2 * 3600e3)
                if data < limite:
                    continue
                gruppo = f.get('gruppo') or f['id']
                idn = an.impronta(gruppo, n['guid'], n['collegamento'], n['titolo'], data)
                if idn in archivio:  # titolo e testo si aggiornano: una correzione della lettura vale anche per il passato
                    archivio[idn].update(titolo=n['titolo'], testo=an.taglia(n['testo']))
                    if f.get('argomento') and f['argomento'] not in archivio[idn].setdefault('argomenti', []):
                        archivio[idn]['argomenti'].append(f['argomento'])
                    continue
                if idn not in archivio:
                    nuove += 1
                    archivio[idn] = {'id': idn, 'fonte': gruppo, 'argomenti': [f['argomento']] if f.get('argomento') else [],
                                     'titolo': n['titolo'], 'testo': an.taglia(n['testo']), 'collegamento': n['collegamento'],
                                     'data': int(data), 'salvata': ora}
            s.update(ultimoSuccesso=ora, ultimoErrore=None if lette else 'Nessuna notizia nella risposta')
            print(f"{f['sigla']}: {len(lette)} lette, {nuove} nuove")
        stato[f['id']] = s
    notizie = sorted((n for n in archivio.values() if n['data'] >= limite), key=lambda n: -n['data'])
    risultato = json.dumps({'aggiornato': ora, 'stato': stato, 'notizie': notizie}, ensure_ascii=False, separators=(',', ':'))
    if '--salva' in sys.argv:  # copia locale, per controlli
        open(sys.argv[sys.argv.index('--salva') + 1], 'w', encoding='utf-8').write(risultato)
    if prova:
        print(f'Prova: {len(notizie)} notizie, niente pubblicato.')
        return
    pubblica(risultato, token)
    print(f'Pubblicate {len(notizie)} notizie nel ramo {RAMO}.')


if __name__ == '__main__':
    main()
