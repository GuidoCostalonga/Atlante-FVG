#!/usr/bin/env bash
# Installa sul server in Italia la lettura di ARC e ACON per atlantefvg.it/news/ (scripts/notizie_italia.py).
# Per Ubuntu o Debian. Uso, sul server:
#   curl -fsSL https://raw.githubusercontent.com/GuidoCostalonga/Atlante-FVG/main/scripts/installa_notizie_italia.sh | sudo bash
# Chiede il permesso di GitHub (fine-grained token, solo Atlante-FVG, «Contents: Read and write»), lo salva in un file
# leggibile solo dal programma e imposta un timer di sistema ogni 15 minuti. Si può rilanciare: aggiorna e basta.
set -euo pipefail

CARTELLA=/opt/notizie-italia
UTENTE=notizie
ENV=/etc/notizie-italia.env
REPO=https://github.com/GuidoCostalonga/Atlante-FVG.git

if [ "$(id -u)" -ne 0 ]; then echo "Serve sudo: rilancia con sudo bash."; exit 1; fi

echo "1/6 Programmi di base"
apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq git python3 python3-venv ca-certificates >/dev/null

echo "2/6 Utente dedicato senza accesso"
id "$UTENTE" >/dev/null 2>&1 || useradd --system --home "$CARTELLA" --shell /usr/sbin/nologin "$UTENTE"

echo "3/6 Codice (solo le cartelle scripts e news del repository)"
if [ ! -d "$CARTELLA/codice/.git" ]; then
  mkdir -p "$CARTELLA"
  git clone --quiet --depth 1 --filter=blob:none --sparse "$REPO" "$CARTELLA/codice"
  git -C "$CARTELLA/codice" sparse-checkout set scripts news
else
  git -C "$CARTELLA/codice" pull --quiet --ff-only
fi

echo "4/6 Librerie Python"
[ -x "$CARTELLA/venv/bin/python" ] || python3 -m venv "$CARTELLA/venv"
"$CARTELLA/venv/bin/pip" install --quiet --upgrade feedparser beautifulsoup4
chown -R "$UTENTE:$UTENTE" "$CARTELLA"

echo "5/6 Permesso di GitHub"
if [ ! -s "$ENV" ]; then
  echo "Incolla il token di GitHub (non si vede mentre scrivi) e premi Invio:"
  read -r -s TOKEN < /dev/tty
  echo
  [ -n "$TOKEN" ] || { echo "Token vuoto: installazione interrotta."; exit 1; }
  umask 077
  printf 'GITHUB_TOKEN=%s\n' "$TOKEN" > "$ENV"
  chown root:"$UTENTE" "$ENV"; chmod 640 "$ENV"
else
  echo "Token già salvato in $ENV (per cambiarlo: sudo rm $ENV e rilancia)."
fi

echo "6/6 Timer ogni 15 minuti"
cat > /etc/systemd/system/notizie-italia.service <<UNIT
[Unit]
Description=Notizie atlantefvg.it: lettura di ARC e ACON dall'Italia
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
User=$UTENTE
EnvironmentFile=$ENV
WorkingDirectory=$CARTELLA/codice
ExecStartPre=-/usr/bin/git -C $CARTELLA/codice pull --quiet --ff-only
ExecStart=$CARTELLA/venv/bin/python scripts/notizie_italia.py
TimeoutStartSec=300
UNIT
cat > /etc/systemd/system/notizie-italia.timer <<UNIT
[Unit]
Description=Notizie atlantefvg.it ogni 15 minuti

[Timer]
OnBootSec=2min
OnUnitActiveSec=15min
Persistent=true

[Install]
WantedBy=timers.target
UNIT
systemctl daemon-reload
systemctl enable --now notizie-italia.timer >/dev/null

echo
echo "Prova di lettura (senza pubblicare):"
sudo -u "$UTENTE" "$CARTELLA/venv/bin/python" "$CARTELLA/codice/scripts/notizie_italia.py" --prova || true
echo
echo "Primo giro vero:"
systemctl start notizie-italia.service && journalctl -u notizie-italia.service -n 6 --no-pager -o cat
echo
echo "Fatto. Il timer gira ogni 15 minuti. Per vedere gli ultimi giri: journalctl -u notizie-italia -n 20"
