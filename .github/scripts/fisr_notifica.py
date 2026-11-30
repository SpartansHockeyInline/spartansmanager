#!/usr/bin/env python3
"""Invia una email riepilogativa quando in fisr-comunicati.json compaiono comunicati nuovi.

- Segreti (Settings > Secrets and variables > Actions): FISR_MAIL_USER (indirizzo Gmail mittente),
  FISR_MAIL_APP_PASSWORD (password per le app), FISR_MAIL_DEST (facoltativo: se manca si usa il mittente).
- Se i segreti mancano non fa nulla.
- fisr-notificati.json elenca i comunicati gia' notificati. Al primo giro viene creato senza inviare nulla.
  Si aggiorna solo dopo un invio riuscito: se l'invio fallisce, il giro successivo riprova.
- PROVA=1: invia una email di prova con l'ultimo comunicato, senza toccare fisr-notificati.json.
- Il repository e' pubblico: nei log solo conteggi, mai indirizzi o messaggi del server di posta.
"""
import json
import os
import re
import smtplib
import ssl
import sys
from email.message import EmailMessage

DATI = os.environ.get("FISR_OUT", "fisr-comunicati.json")
STATO = os.environ.get("FISR_STATO", "fisr-notificati.json")
CATEGORIE = {"generali": "Comunicati generali", "campionati": "Comunicati campionati"}


def chiave(c):
    # il numero del download resta uguale anche se la federazione ritocca il titolo
    m = re.search(r"[?&]download=(\d+)", c.get("url", ""))
    return m.group(1) if m else c.get("url", "")


def tutti(dati):
    for cat in CATEGORIE:
        for stagione in dati.get(cat, {}).values():
            for c in stagione.get("comunicati", []):
                if chiave(c):
                    yield cat, c


def data_it(d):
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", d or "")
    return f"{m[3]}/{m[2]}/{m[1]}" if m else (d or "")


def componi(nuovi, mittente, dest, prova=False):
    n = len(nuovi)
    msg = EmailMessage()
    oggetto = "1 nuovo comunicato FISR" if n == 1 else f"{n} nuovi comunicati FISR"
    msg["Subject"] = ("[PROVA] " if prova else "") + oggetto + " - Hockey Inline"
    msg["From"] = mittente
    msg["To"] = dest
    righe = []
    for cat, titolo_cat in CATEGORIE.items():
        voci = sorted((c for k, c in nuovi if k == cat), key=lambda c: (c.get("data", ""), c.get("id", "")))
        if not voci:
            continue
        righe.append(titolo_cat.upper())
        for c in voci:
            righe += ["", f"{c.get('titolo', 'Comunicato')} ({data_it(c.get('data'))})", c["url"]]
        righe.append("")
    righe.append("Email automatica di Spartans Manager.")
    msg.set_content("\n".join(righe))
    return msg


def invia(msg, utente, password):
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context(), timeout=60) as s:
        s.login(utente, password)
        s.send_message(msg)


def salva_stato(chiavi):
    with open(STATO, "w", encoding="utf-8") as f:
        json.dump({"notificati": sorted(chiavi)}, f, indent=1)
        f.write("\n")


def main():
    utente = os.environ.get("FISR_MAIL_USER", "").strip()
    # Google mostra la password per le app a gruppi di 4 caratteri: gli spazi si tolgono
    password = "".join(os.environ.get("FISR_MAIL_APP_PASSWORD", "").split())
    dest = os.environ.get("FISR_MAIL_DEST", "").strip() or utente
    prova = os.environ.get("PROVA") == "1"
    if not utente or not password:
        print("Notifica email non configurata (Secrets mancanti): non faccio nulla.")
        return 1 if prova else 0
    if re.search(r"[,;\s]", dest):
        print("FISR_MAIL_DEST deve contenere un solo indirizzo.")
        return 1

    with open(DATI, encoding="utf-8") as f:
        elenco = list(tutti(json.load(f)))
    stato = None
    if os.path.exists(STATO):
        with open(STATO, encoding="utf-8") as f:
            stato = set(json.load(f)["notificati"])

    if prova:
        if not elenco:
            print("Nessun comunicato disponibile per la prova.")
            return 1
        nuovi = [max(elenco, key=lambda x: x[1].get("data", ""))]
    elif stato is None:
        salva_stato({chiave(c) for _, c in elenco})
        print(f"Primo giro: {len(elenco)} comunicati segnati come gia' noti, nessuna email.")
        return 0
    else:
        visti, nuovi = set(stato), []
        for cat, c in elenco:
            if chiave(c) not in visti:
                visti.add(chiave(c))
                nuovi.append((cat, c))
        if not nuovi:
            print("Nessun comunicato nuovo da notificare.")
            return 0

    try:
        invia(componi(nuovi, utente, dest, prova), utente, password)
    except Exception as e:  # il testo dell'errore puo' contenere indirizzi: solo tipo e codice
        print(f"Invio non riuscito: {type(e).__name__} {getattr(e, 'smtp_code', '')}".rstrip())
        return 1
    if prova:
        print("Email di prova inviata.")
    else:
        salva_stato(stato | {chiave(c) for _, c in nuovi})
        print(f"Email inviata: {len(nuovi)} comunicati nuovi.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
