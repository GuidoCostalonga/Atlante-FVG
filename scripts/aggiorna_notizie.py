#!/usr/bin/env python3
"""Notizie (atlantefvg.it/news/): raccolta delle fonti.

Legge i feed di news/fonti.json (RSS o Atom e pagine HTML), riconosce i doppioni anche fra le sezioni della stessa
testata («gruppo»: la notizia compare una volta, con tutti i suoi argomenti), tiene le notizie degli
ultimi GIORNI giorni e scrive un solo file JSON, pubblicato dal lavoro nel ramo notizie-dati e letto dalla pagina.
Una fonte che non risponde non ferma le altre: il suo errore resta nel file e la pagina lo mostra.

Uso: python scripts/aggiorna_notizie.py precedente.json nuovo.json
"""
import concurrent.futures as cf
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

import feedparser
from bs4 import BeautifulSoup

QUI = os.path.dirname(os.path.abspath(__file__))
FONTI = os.path.join(QUI, '..', 'news', 'fonti.json')
UA = 'Politichese/1.0 (+https://atlantefvg.it/news/; lettore di notizie istituzionali)'
ROMA = ZoneInfo('Europe/Rome')
GIORNI = 7
MASSIMO_TESTO = 300

MESI = {m: i + 1 for i, m in enumerate(['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio',
                                        'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'])}
MESI.update({k[:3]: v for k, v in list(MESI.items())})


# ---------------------------------------------------------------- testo e date

def pulisci(testo):
    """Testo semplice da HTML, anche codificato due volte, con gli spazi sistemati."""
    if not testo:
        return ''
    t = testo
    for _ in range(2):
        if '<' in t or '&' in t:
            t = BeautifulSoup(t, 'html.parser').get_text(' ')
    t = re.sub(r'\s+', ' ', t.replace('\xa0', ' ')).strip()
    # coda aggiunta da alcuni feed WordPress: «L'articolo … proviene da Agenzia Dire.», «Questo articolo … proviene da LaPresse»
    return re.sub(r"\s*(?:L['’]articolo|Questo articolo) .{0,400}? proviene da [^.]{1,80}\s?\.?$", '', t).strip()


def taglia(testo, n=MASSIMO_TESTO):
    if len(testo) <= n:
        return testo
    return testo[:n].rsplit(' ', 1)[0].rstrip(' ,;:.') + '…'


def data_italiana(testo):
    """Millisecondi da «04.12.2026 13:53», «05/03/2026» o «4 dicembre 2026, ore 9.05». None se non c'è una data."""
    m = re.search(r'(\d{1,2})[./-](\d{1,2})[./-](\d{4})(?:[ ,T]+(?:ore\s*)?(\d{1,2})[:.](\d{2}))?', testo)
    if m:
        g, me, a, h, mi = m.groups()
    else:
        m = re.search(r'(\d{1,2})\s+([a-zà]{3,9})\.?\s+(\d{4})(?:[ ,]+(?:ore\s*)?(\d{1,2})[:.](\d{2}))?', testo, re.I)
        if not m or m.group(2).lower() not in MESI:
            return None
        g, me, a, h, mi = m.group(1), MESI[m.group(2).lower()], m.group(3), m.group(4), m.group(5)
    try:
        if h is None:  # ora scritta più avanti, separata dalla data
            dopo = testo[m.end():m.end() + 30]
            o = re.search(r'(?<!\d)([01]?\d|2[0-3])[:.]([0-5]\d)(?!\d)', dopo)
            h, mi = (o.group(1), o.group(2)) if o else (0, 0)
        d = datetime(int(a), int(me), int(g), int(h), int(mi), tzinfo=ROMA)
        return int(d.timestamp() * 1000)
    except ValueError:
        return None


def data_feed(voce):
    for chiave in ('published', 'updated', 'created'):
        valore = voce.get(chiave)
        if not valore:
            continue
        try:
            d = parsedate_to_datetime(valore)
            if d.tzinfo is None:
                d = d.replace(tzinfo=ROMA)
            return int(d.timestamp() * 1000)
        except (TypeError, ValueError, IndexError):
            pass
        try:
            d = datetime.fromisoformat(valore.replace('Z', '+00:00'))
            if d.tzinfo is None:
                d = d.replace(tzinfo=ROMA)
            return int(d.timestamp() * 1000)
        except ValueError:
            pass
        it = data_italiana(valore)
        if it:
            return it
        struttura = voce.get(chiave + '_parsed')
        if struttura:
            return int(time.mktime(struttura) * 1000) - int(time.timezone * 1000)
    return None


# ---------------------------------------------------------------- doppioni

def normalizza_collegamento(u):
    u = (u or '').strip()
    if not u:
        return ''
    try:
        p = urllib.parse.urlsplit(u.replace(' ', '%20'))
        if not p.hostname:
            return u.lower()
        host = p.hostname.lower()
        host = host[4:] if host.startswith('www.') else host
        percorso = re.sub(r'/{2,}', '/', p.path)
        percorso = re.sub(r';jsessionid=[^/?]*', '', percorso, flags=re.I)
        if len(percorso) > 1:
            percorso = percorso.rstrip('/')
        togli = {'fbclid', 'gclid', 'ref', 'refresh_ce', 'amp'}
        parametri = sorted(q for q in p.query.split('&') if q and not q.split('=')[0].lower().startswith('utm_')
                           and q.split('=')[0].lower() not in togli)
        porta = f':{p.port}' if p.port not in (None, 80, 443) else ''
        return f'https://{host}{porta}{percorso}' + ('?' + '&'.join(parametri) if parametri else '')
    except ValueError:
        return u.lower()


def impronta(fonte, guid, collegamento, titolo, data):
    """Stesso calcolo dell'app Android: guid se c'è, altrimenti collegamento normalizzato."""
    if guid and guid.strip():
        g = guid.strip()
        chiave = 'c:' + normalizza_collegamento(g) if g.lower().startswith(('http://', 'https://')) else 'g:' + g
    elif collegamento:
        chiave = 'c:' + normalizza_collegamento(collegamento)
    else:
        chiave = f't:{titolo.strip().lower()}|{data}'
    return hashlib.sha256(f'{fonte}|{chiave}'.encode()).hexdigest()


# ---------------------------------------------------------------- lettura delle fonti

def scarica(url):
    # siti lenti (Regione): un secondo tentativo dopo una pausa, come nel lavoro dei Bandi
    for tentativo in range(2):
        try:
            return _scarica(url)
        except IOError as e:
            if tentativo or ('errore 4' in str(e) and 'errore 429' not in str(e)):
                raise
            time.sleep(30 if 'errore 429' in str(e) else 10)  # 429: troppe richieste (Google News), si aspetta di più


def _scarica(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'it-IT,it;q=0.9'})
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            corpo = r.read()
            if not corpo:
                raise IOError(f'Il sito ha risposto senza contenuto (codice {r.status}): forse blocca i lettori automatici')
            return corpo, r.geturl(), r.headers.get_content_charset()
    except urllib.error.HTTPError as e:
        raise IOError(f'Il sito ha risposto con errore {e.code}') from None
    except urllib.error.URLError as e:
        motivo = str(e.reason)
        if 'timed out' in motivo:
            raise IOError('Il sito non ha risposto entro 45 secondi') from None
        if 'reset' in motivo or 'refused' in motivo:
            raise IOError('Il sito ha chiuso la connessione') from None
        raise IOError(f'Sito non raggiungibile ({motivo})') from None
    except ConnectionError:
        raise IOError('Il sito ha chiuso la connessione') from None
    except TimeoutError:
        raise IOError('Il sito non ha risposto entro 45 secondi') from None


def leggi_rss(corpo, base):
    f = feedparser.parse(corpo)
    if not f.entries and (f.bozo or not f.feed):
        raise IOError('La risposta non è un feed RSS o Atom leggibile')
    notizie = []
    for v in f.entries:
        titolo = pulisci(v.get('title', ''))
        if not titolo:
            continue
        testo = v.get('summary') or ''
        if not testo and v.get('content'):
            testo = v.content[0].get('value', '')
        link = v.get('link') or ''
        guid = v.get('id') or None
        if not link and guid and guid.startswith('http'):
            link = guid
        notizie.append({'titolo': titolo, 'testo': pulisci(testo), 'collegamento': urllib.parse.urljoin(base, link),
                        'guid': guid, 'data': data_feed(v)})
    return notizie


def leggi_html(corpo, base, charset, regole):
    pagina = BeautifulSoup(corpo, 'html.parser', from_encoding=charset)
    notizie = []
    if regole.get('selettoreElemento'):
        for el in pagina.select(regole['selettoreElemento']):
            a = el.select_one(regole.get('selettoreCollegamento') or 'a[href]') or el.select_one('a[href]')
            if not a or not a.get('href'):
                continue
            t = el.select_one(regole['selettoreTitolo']) if regole.get('selettoreTitolo') else None
            titolo = pulisci(t.get_text(' ') if t else (a.get('title') or a.get_text(' ')))
            d = el.select_one(regole['selettoreData']) if regole.get('selettoreData') else None
            testo_data = d.get_text(' ') if d else el.get_text(' ')
            s = el.select_one(regole['selettoreSommario']) if regole.get('selettoreSommario') else None
            sommario = pulisci(s.get_text(' ')) if s else ''
            if not sommario:  # HTML malformato: testo dell'elemento senza titolo e data
                sommario = pulisci(el.get_text(' ')).replace(titolo, '')
                if d:
                    sommario = sommario.replace(pulisci(testo_data), '')
                sommario = sommario.strip(' -|')
            if titolo:
                notizie.append({'titolo': titolo, 'testo': sommario, 'collegamento': urllib.parse.urljoin(base, a['href']),
                                'guid': None, 'data': data_italiana(testo_data)})
    elif regole.get('filtroCollegamento'):
        filtro = regole['filtroCollegamento'].lower()
        visti = set()
        for a in pagina.find_all('a', href=True):
            if filtro not in a['href'].lower():
                continue
            link = urllib.parse.urljoin(base, a['href'])
            chiave = normalizza_collegamento(link)
            if chiave in visti:
                continue
            # il testo del collegamento può essere generico («news 1», «leggi tutto»): si cercano altri collegamenti
            # allo stesso indirizzo e, se serve, il titolo nel blocco che contiene il collegamento
            testi = [pulisci(x.get_text(' ')) or pulisci(x.get('title', '')) for x in pagina.find_all('a', href=True)
                     if normalizza_collegamento(urllib.parse.urljoin(base, x['href'])) == chiave]
            buoni = [t for t in testi if not _generico(t)]
            titolo = max(buoni, key=len) if buoni else ''
            visti.add(chiave)
            blocco = a.parent
            for _ in range(6):  # risale fino al blocco che contiene una data, senza prendere tutta la pagina
                if blocco.parent is None or data_italiana(blocco.get_text(' ')):
                    break
                testo_padre = blocco.parent.get_text(' ')
                if len(testo_padre) > 1500 or len({x['href'] for x in blocco.parent.find_all('a', href=True)}) > 3:
                    break
                blocco = blocco.parent
                if data_italiana(testo_padre):
                    break
            testo_blocco = pulisci(blocco.get_text(' '))
            if not titolo:
                titolo = _titolo_dal_blocco(blocco, testo_blocco, testi)
            if not titolo:
                continue
            for t in testi:  # toglie dal sommario i testi generici dei collegamenti
                testo_blocco = testo_blocco.replace(t, ' ') if _generico(t) else testo_blocco
            sommario = testo_blocco.replace(titolo, '')
            sommario = re.sub(r'\d{1,2}[./]\d{1,2}[./]\d{4}|(?<!\d)([01]?\d|2[0-3])[:.][0-5]\d(?!\d)|(?i:leggi tutto)', '', sommario)
            notizie.append({'titolo': titolo, 'testo': re.sub(r'\s+', ' ', sommario).strip(' -|'),
                            'collegamento': link, 'guid': None, 'data': data_italiana(testo_blocco)})
    else:
        raise IOError('Regole HTML incomplete in news/fonti.json')
    if not notizie:
        raise IOError('Nessuna notizia trovata nella pagina: forse il sito ha cambiato aspetto')
    return notizie


def _generico(t):
    t = (t or '').strip()
    return len(t) < 12 or bool(re.fullmatch(r'(?i)(news|notizi[ae]|comunicato|leggi( tutto| di più)?|continua|dettaglio|vai|apri|altro)\W*\d*', t))


def _titolo_dal_blocco(blocco, testo_blocco, generici):
    """Titolo da un'intestazione del blocco oppure dalla prima frase in maiuscolo (stile dei comunicati ACON)."""
    for tag in blocco.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'strong', 'b']):
        t = pulisci(tag.get_text(' '))
        if not _generico(t) and t not in generici:
            return t
    t = testo_blocco
    for g in generici:
        t = t.replace(g, ' ')
    t = re.sub(r'\d{1,2}[./]\d{1,2}[./]\d{4}|(?<!\d)([01]?\d|2[0-3])[:.][0-5]\d(?!\d)', ' ', t)
    t = re.sub(r'\s+', ' ', t).strip()
    m = re.match(r'([^a-zà-ÿ]{12,}?)(?=\s+\(?[A-ZÀ-Ý]?[a-zà-ÿ]|\s*\(ACON\)|$)', t)
    if m and sum(c.isalpha() for c in m.group(1)) >= 8:
        return m.group(1).strip(' -|')
    return ''


def leggi_fonte(f):
    corpo, finale, charset = scarica(f['indirizzo'])
    if f.get('metodo', 'rss') == 'html':
        return leggi_html(corpo, finale, charset, f.get('html') or {})
    notizie = leggi_rss(corpo, finale)
    if f.get('googleNews'):
        # Google News: il titolo finisce con « - nome del sito», il sommario ripete il titolo
        for n in notizie:
            t = re.sub(r'\s+-\s+[^-]{3,120}$', '', n['titolo'])
            for regola in f.get('togliDalTitolo', []):
                t = re.sub(regola, '', t)
            n['titolo'], n['testo'] = t.strip(), ''
    # «escludi»: espressioni regolari sui titoli da scartare (per esempio le edizioni del giornale radio)
    if f.get('escludi'):
        notizie = [n for n in notizie if not any(re.search(r, n['titolo']) for r in f['escludi'])]
    return notizie


# ---------------------------------------------------------------- giro completo

def main(precedente_file, nuovo_file):
    fonti = json.load(open(FONTI, encoding='utf-8'))['fonti']
    try:
        prima = json.load(open(precedente_file, encoding='utf-8'))
    except (OSError, ValueError):
        prima = {}
    stato = prima.get('stato', {})
    # le notizie del vecchio formato (senza argomenti) si rileggono da capo
    archivio = {n['id']: n for n in prima.get('notizie', []) if 'argomenti' in n}
    ora = int(time.time() * 1000)
    limite = ora - GIORNI * 864e5

    # le fonti con «server»: «italia» le legge solo il server in Italia (scripts/notizie_italia.py)
    attive = [f for f in fonti if f.get('attiva', True) and f.get('indirizzo') and f.get('server') != 'italia']
    dirette = [f for f in attive if not f.get('googleNews')]
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        esiti = dict(zip([f['id'] for f in dirette], pool.map(lambda f: _prova(leggi_fonte, f), dirette)))
    # Google News risponde 429 se riceve più ricerche insieme: una alla volta, con una pausa
    for f in attive:
        if f.get('googleNews'):
            esiti[f['id']] = _prova(leggi_fonte, f)
            time.sleep(5)
    esiti = {f['id']: esiti[f['id']] for f in attive}

    righe_esito = []
    for f in attive:
        s = stato.get(f['id'], {})
        notizie, errore = esiti[f['id']]
        s['ultimoTentativo'] = ora
        if errore:
            s['ultimoErrore'] = errore
            righe_esito.append(f"{f['sigla']} {f.get('argomento') or ''}: errore, {errore}")
            stato[f['id']] = s
            continue
        nuove = 0
        for n in notizie:
            data = min(n['data'] or ora, ora + 2 * 3600e3)
            if data < limite:
                continue
            gruppo = f.get('gruppo') or f['id']
            idn = impronta(gruppo, n['guid'], n['collegamento'], n['titolo'], data)
            argomento = f.get('argomento')
            if idn in archivio:
                vecchia = archivio[idn]
                if argomento and argomento not in vecchia.get('argomenti', []):
                    vecchia['argomenti'] = sorted(vecchia.get('argomenti', []) + [argomento])
                continue
            nuove += 1
            archivio[idn] = {'id': idn, 'fonte': gruppo, 'argomenti': [argomento] if argomento else [],
                             'titolo': n['titolo'], 'testo': taglia(n['testo']),
                             'collegamento': n['collegamento'], 'data': int(data), 'salvata': ora}
        s.update(ultimoSuccesso=ora, ultimoErrore=None if notizie else 'Nessuna notizia nella risposta')
        stato[f['id']] = s
        righe_esito.append(f"{f['sigla']} {f.get('argomento') or ''}: {len(notizie)} lette, {nuove} nuove")

    notizie = sorted((n for n in archivio.values() if n['data'] >= limite), key=lambda n: (-n['data'], -n['salvata']))
    # pulizia dell'archivio: le regole «escludi» valgono anche per le notizie già salvate (Google News a volte propone
    # documenti PDF e pagine di servizio del sito al posto dei comunicati) e, per le fonti lette tramite Google News,
    # lo stesso titolo arrivato con due collegamenti diversi si tiene una volta sola, nella copia salvata per prima
    escludi = {}
    for f in fonti:
        escludi.setdefault(f.get('gruppo') or f['id'], []).extend(f.get('escludi') or [])
    da_google = {f.get('gruppo') or f['id'] for f in fonti if f.get('googleNews')}
    notizie = [n for n in notizie if not any(re.search(r, n['titolo']) for r in escludi.get(n['fonte'], []))]
    prime = {}
    for n in notizie:
        if n['fonte'] in da_google:
            chiave = (n['fonte'], ' '.join(n['titolo'].lower().split()))
            if chiave not in prime or n['salvata'] < prime[chiave]['salvata']:
                prime[chiave] = n
    notizie = [n for n in notizie if n['fonte'] not in da_google or prime[(n['fonte'], ' '.join(n['titolo'].lower().split()))] is n]
    risultato = {
        'aggiornato': ora,
        'fonti': [{k: f.get(k) for k in ('id', 'gruppo', 'nome', 'sigla', 'argomento', 'indirizzo', 'metodo', 'categoria', 'colore', 'attiva', 'nota', 'googleNews', 'server')} for f in fonti],
        'stato': {k: v for k, v in stato.items() if any(f['id'] == k for f in attive)},
        'notizie': notizie,
    }
    with open(nuovo_file, 'w', encoding='utf-8') as out:
        json.dump(risultato, out, ensure_ascii=False, separators=(',', ':'))
    print('\n'.join(righe_esito))
    print(f'Notizie in archivio: {len(notizie)}.')


def _prova(funzione, f):
    try:
        return funzione(f), None
    except Exception as e:
        return [], str(e) or e.__class__.__name__


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
