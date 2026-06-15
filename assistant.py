"""
Lab 12 — Assistente privato in azienda (Corso «AI in azienda», Capitolo 12).

Un assistente che gira INTERAMENTE in locale (Ollama) e risponde sui TUOI
documenti. Il recupero è volutamente semplice (per parole chiave): serve a far
funzionare la catena completa in locale. Il RAG "serio" arriva nel Lab 16.

Dipendenze: nessuna (solo libreria standard). Richiede Ollama in esecuzione.
"""
import json
import os
import urllib.request
from pathlib import Path


def carica_env(percorso=".env"):
    if os.path.exists(percorso):
        with open(percorso, encoding="utf-8") as f:
            for riga in f:
                riga = riga.strip()
                if riga and not riga.startswith("#") and "=" in riga:
                    chiave, valore = riga.split("=", 1)
                    os.environ.setdefault(chiave.strip(), valore.strip())


carica_env()

MODEL = os.environ.get("MODEL", "llama3.1")
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434/api/chat")
CARTELLA_DOCS = Path(os.environ.get("DOCS", "docs"))
TOP_PARAGRAFI = int(os.environ.get("TOP_PARAGRAFI", "4"))


def carica_paragrafi():
    """Legge i documenti e li spezza in paragrafi, ciascuno con la sua fonte."""
    paragrafi = []
    for file in sorted(CARTELLA_DOCS.glob("*.md")):
        for blocco in file.read_text(encoding="utf-8").split("\n\n"):
            blocco = blocco.strip()
            if blocco:
                paragrafi.append((file.name, blocco))
    return paragrafi


def recupera(domanda, paragrafi):
    """Recupero semplice: i paragrafi con più parole in comune con la domanda."""
    parole = {p.lower() for p in domanda.split() if len(p) > 3}
    punteggi = []
    for fonte, testo in paragrafi:
        punti = sum(1 for p in parole if p in testo.lower())
        if punti:
            punteggi.append((punti, fonte, testo))
    punteggi.sort(reverse=True, key=lambda x: x[0])
    return punteggi[:TOP_PARAGRAFI]


def chiama_modello(messaggi):
    payload = {"model": MODEL, "messages": messaggi, "stream": False}
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        OLLAMA_URL, data=data, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))["message"]["content"]


def rispondi(domanda, paragrafi):
    contesto = recupera(domanda, paragrafi)
    fonti = (
        "\n\n".join(f"[{fonte}] {testo}" for _, fonte, testo in contesto)
        if contesto
        else "(nessun documento pertinente trovato)"
    )
    system = (
        "Sei l'assistente interno dell'azienda. Rispondi in italiano usando SOLO "
        "le informazioni nei documenti qui sotto. Se la risposta non c'è, dillo "
        "chiaramente invece di inventare.\n\n"
        f"Documenti:\n{fonti}"
    )
    return chiama_modello(
        [
            {"role": "system", "content": system},
            {"role": "user", "content": domanda},
        ]
    )


def main():
    paragrafi = carica_paragrafi()
    print(
        f"Assistente locale pronto: {len(paragrafi)} paragrafi da '{CARTELLA_DOCS}'. "
        "(Ctrl+C per uscire)"
    )
    print("Prova della privacy: stacca la rete e riprova — gira tutto in locale.\n")
    while True:
        try:
            domanda = input("Tu> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nA presto!")
            return
        if domanda:
            print(f"\nAssistente> {rispondi(domanda, paragrafi)}\n")


if __name__ == "__main__":
    main()
