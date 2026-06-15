# Lab 13 — Un assistente privato in azienda

Laboratorio del **Capitolo 13**. Un assistente che gira **interamente in locale**
(via Ollama) e risponde sui **tuoi documenti**, senza inviare nulla all'esterno.
Il recupero qui è **semplice** (per parole chiave): serve a far funzionare la
catena completa in locale. Il RAG "serio" è il [Lab 17](../lab-17-knowledge-base).

## Obiettivi

- collegare un **modello locale** (Cap. 11) ai tuoi documenti;
- verificare la **privacy** con la prova "a rete staccata" (Cap. 10);
- preparare la base che il Lab 17 potenzierà con il RAG.

## Prerequisiti

- **Python 3.9+** (solo libreria standard).
- **[Ollama](https://ollama.com)** con un modello dimensionato sulla tua macchina
  (Cap. 12). Sul MacBook di riferimento (96 GB) puoi usare modelli grandi; altrove
  parti da un 7B–8B:
  ```bash
  ollama pull llama3.1
  ```

## Uso

```bash
cp .env.example .env        # opzionale: personalizza modello e cartella docs
python assistant.py
```

Poi fai domande sui documenti in `docs/`, ad esempio:
- «Quanti giorni di ferie ho all'anno?»
- «Qual è la soglia per i rimborsi pasti?»

### La prova della privacy

Stacca la connessione di rete e riprova: l'assistente continua a rispondere.
È la dimostrazione concreta che i dati **non escono** dalla macchina.

## Struttura

```
lab-13-assistente-locale/
├── assistant.py        # carica i documenti, recupera, risponde (loop)
├── docs/               # i tuoi documenti (Markdown)
│   └── manuale-interno.md
├── .env.example
└── requirements.txt
```

## Esercizi

1. Aggiungi un tuo documento in `docs/` e verifica che l'assistente lo usi.
2. Cambia il modello in `.env` e confronta qualità e velocità (Cap. 12).
3. Fai una domanda la cui risposta **non** è nei documenti: l'assistente dovrebbe
   dire che non la trova, non inventare.

## ⚠️ Nota

Per gli esperimenti usa documenti **non sensibili**. La prova "a rete staccata"
è il controllo che conta: non dare per scontata la privacy, verificala.

---

*Parte del corso «AI in azienda». Walkthrough video e contatti sul sito del corso.*
