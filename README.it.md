# Memoracta: memoria operativa

**Verified Operational Memory**

> Memoracta esplora come i team IT possano trasformare evidenze operative in conoscenza riutilizzabile e verificabile.
>
> Il suo scopo è aiutare i team a recuperare precedenti pertinenti, comprenderne il contesto e valutare se soluzioni passate siano applicabili a nuovi incidenti.

Questo repository è un **progetto concettuale autonomo con un kit di valutazione**, non il codice sorgente completo di un prodotto commerciale. Contiene materiale esplicativo originale ed esempi interamente sintetici. Non contiene un prodotto eseguibile, connettori, modelli AI o benchmark di produzione.

Per MSP, service desk e supporto applicativo interessati alla revisione basata sulle evidenze.

[Sito ufficiale](https://memoracta-official.pages.dev/) · [Contatti e collaborazione](mailto:memoracta@gmail.com) · [English](README.md)

## Perché il problema conta

I team spesso trovano un vecchio ticket che sembra familiare. La somiglianza dei sintomi non dimostra che la causa sia la stessa né che sia sicuro ripetere un intervento precedente. Una memoria operativa utile conserva cosa è stato osservato, da dove proviene l’evidenza, cosa è cambiato, cosa è successo dopo e quali condizioni delimitavano il risultato.

## Esplora il concetto

- [Definizione del problema](docs/problem-definition.md)
- [Concetto di memoria operativa](docs/operational-memory-concept.md)
- [Architettura concettuale](docs/architecture-overview.md)
- [Evidenze e provenienza](docs/evidence-and-provenance.md)
- [Limiti](docs/limitations.md)
- [Metodologia di valutazione](docs/evaluation-methodology.md)
- [Kit di valutazione](evaluation-kit/README.md)
- [Esempi sintetici](examples/synthetic-incidents.json)

## Prova cartacea

Non serve software. Leggi l’incidente obiettivo e i precedenti candidati nei file JSON, applica cutoff temporale e regole del kit, quindi confronta il giudizio con le etichette attese. Sono risposte illustrative per un piccolo esercizio redatto a mano. Non sono risultati misurati del prodotto, un benchmark AI o evidenza di prestazioni in produzione.

## Esegui i test di regressione (facoltativo)

Per l'esercizio cartaceo non serve software. Per eseguire la piccola suite di regressione basata sulla libreria standard, dalla directory radice del repository usa Python:

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
python -m unittest discover -s evaluation-kit -p "test_*.py" -v
```

I test coprono solo le fixture sintetiche e le regole documentate per cutoff e prerequisiti. Non testano il prodotto commerciale, la qualità dell'AI, il comportamento aziendale o la readiness produttiva.

## Perimetro e stato

Gli esempi distinguono fatti, ipotesi, evidenze e conclusioni. L’esito successivo non prova la causalità; un’etichetta “compatibile” non autorizzerebbe un intervento operativo. Le fixture attuali mostrano esiti incompatibili e indeterminati; la checklist riserva “compatibile” ai casi in cui condizioni pertinenti e prerequisiti dell’intervento sono sostenuti esplicitamente da evidenze.

Non si afferma che retrieval AI, verifica semantica, ricerca basata su embedding, deployment aziendale o prontezza alla produzione siano stati validati. Vedi [Limiti](docs/limitations.md).

## Sviluppo e trasparenza sull'AI

**Dichiarazione del fondatore:** questo bundle è stato sviluppato in modo indipendente dal fondatore. ChatGPT e Codex sono stati usati come strumenti di supporto per programmazione, documentazione, test e revisione. Il fondatore resta responsabile dei controlli finali e delle dichiarazioni tecniche qui presentate; l'uso di strumenti AI non garantisce correttezza, sicurezza o completezza.

Questo bundle metodologico autonomo usa esclusivamente dati sintetici e non è stato validato in ambienti aziendali reali. Retrieval con embedding e benchmark AI non sono validati. Il bundle non certifica la sicurezza del prodotto commerciale Memoracta e non dimostra readiness produttiva né autorizza l'uso in produzione. Una persona deve verificare le evidenze e approvare in modo indipendente ogni decisione operativa.

## Ambito delle licenze

L'helper Python di regressione e i relativi test sono rilasciati con licenza MIT. La documentazione originale e le fixture JSON sintetiche sono rilasciate con CC BY 4.0. Consulta [LICENSES.it.md](LICENSES.it.md) ([English](LICENSES.md)) per l'ambito preciso dei file e le esclusioni. Queste licenze sul diritto d'autore non concedono diritti sul nome o marchio Memoracta, sul prodotto commerciale o sul relativo codice sorgente.

## Contributi

Leggi [CONTRIBUTING.it.md](CONTRIBUTING.it.md) ([English](CONTRIBUTING.md)). Non inviare ticket cliente, log, dati personali, credenziali o dettagli operativi confidenziali. Gli ambiti e le esclusioni delle licenze per file sono descritti in [LICENSES.md](LICENSES.md).

## Sicurezza

Per le segnalazioni consulta [SECURITY.it.md](SECURITY.it.md) ([English](SECURITY.md)). Non inserire dati sensibili in issue pubbliche.
