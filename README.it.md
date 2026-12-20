# Office Agent Pack — 60s Tech

[English](README.md) | **Italiano**

Plugin gratuito Claude Code per lavoro d'ufficio guidato: **email, verbali, preventivi, documenti, scadenze, controllo dati e privacy**, con controllo umano prima di inviare, pagare, firmare o archiviare.

Non agente autonomo magico: workflow, prompt, template e checklist verificabili.

## Installazione un comando

Claude Code v2.1.292+:

```bash
claude plugin install office-agent-pack --marketplace 60stech/office-agent-pack
```

Versioni precedenti:

```bash
claude plugin marketplace add 60stech/office-agent-pack
claude plugin install office-agent-pack@60stech
```

Aggiorna: `claude plugin update office-agent-pack@60stech` · Rimuovi: `claude plugin uninstall office-agent-pack@60stech`

## Uso

```text
Usa office-agent-pack: riassumi thread email, estrai azioni/scadenze, prepara bozza. Non inviare.
Trasforma appunti in verbale attività/responsabile/scadenza/stato. Mancanti [DA VERIFICARE].
Costruisci preventivo da templates/preventivo.csv mostrando calcoli.
Estrai scadenze con fonte e certezza.
Controllo privacy di questo testo prima di condividerlo.
```

Agenti: checker Haiku sola lettura, assistant Sonnet bozze/tabelle, reviewer Opus preventivi/documenti/privacy rischiosi.

Script locali opzionali:

```bash
python3 scripts/check_csv.py examples/dati-finti.csv
python3 scripts/quote_calc.py
```

## Controllo umano e privacy
AI prepara, umano approva prima invio/pagamento/firma/archiviazione. Fatti separati da assunzioni, incerti [DA VERIFICARE]. Maschera CF, IBAN, dati sanitari/finanziari, credenziali; prima dati finti. Riassunti non sono consulenza legale/fiscale. Preventivi: verifica prezzi, IVA, validità.

## Verifica prima installare
Leggi skill, agenti, manifesti e script. Checker/reviewer sola lettura; assistant Edit/Write bozze. Niente rete/download/hook/MCP/richieste segreti v0.1.0. Script stdlib: controllo CSV sola lettura e calcolo esempio, niente scritture/rete/sottoprocessi. Prova progetto test dati finti, backup `.claude`. Mai credenziali/documenti sensibili non mascherati in chatbot pubblici.

Guide/video: https://60stech.it
