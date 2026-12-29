# Memoracta: Operational Memory

**Verified Operational Memory**

> Memoracta explores how IT teams can turn operational evidence into reusable, verifiable knowledge.
>
> Its purpose is to help teams retrieve relevant precedents, understand their context, and evaluate whether previous solutions are applicable to new incidents.

This repository is an **independent concept and evaluation kit**, not the complete source code of a commercial product. It contains original explanatory material and wholly synthetic examples. It does not contain a running product, connector, AI model, or production benchmark.

For MSPs, service desks and application support teams exploring evidence-based review.

[Official website](https://memoracta-official.pages.dev/) · [Contact and collaboration](mailto:memoracta@gmail.com) · [Italiano](README.it.md)

## Why this problem matters

Teams often find an old ticket that looks familiar. Similar symptoms alone do not establish that the same cause is present or that a prior intervention is safe to repeat. Useful operational memory preserves what was observed, where evidence came from, what changed, what happened afterward, and which conditions bounded the result.

## Explore the concept

- [Problem definition](docs/problem-definition.md)
- [Operational memory concept](docs/operational-memory-concept.md)
- [Conceptual architecture](docs/architecture-overview.md)
- [Evidence and provenance](docs/evidence-and-provenance.md)
- [Limitations](docs/limitations.md)
- [Evaluation methodology](docs/evaluation-methodology.md)
- [Evaluation kit](evaluation-kit/README.md)
- [Synthetic examples](examples/synthetic-incidents.json)

## Try the paper exercise

No software is required. Read a target incident and candidate precedents in the JSON fixtures, apply the timestamp cutoff and evidence rules in the evaluation kit, then compare your judgments with the expected labels. These labels are illustrative answers for a small authored exercise. They are not measured product results, an AI benchmark, or evidence of production performance.

## Run the regression tests (optional)

The paper exercise needs no software. To run its small standard-library regression suite from the repository root, use Python:

```powershell
$env:PYTHONDONTWRITEBYTECODE = "1"
python -m unittest discover -s evaluation-kit -p "test_*.py" -v
```

The tests cover only the synthetic fixtures and the documented cutoff/precondition rules. They do not test the commercial product, AI quality, enterprise behavior, or production readiness.

## Scope and status

The examples distinguish facts, hypotheses, evidence, and conclusions. A prior outcome is not proof of causation, and a “compatible” label would not be operational authorization. The current fixtures include incompatible and indeterminate outcomes; the checklist reserves “compatible” for cases where relevant conditions and action preconditions are explicitly supported by evidence.

This project makes no claim that AI retrieval, semantic verification, embedding-based search, enterprise deployment, or production readiness has been validated. See [Limitations](docs/limitations.md).

## Development and AI transparency

**Founder statement:** this bundle was developed independently by the founder. ChatGPT and Codex were used as support tools for programming, documentation, tests, and review. The founder remains responsible for final checks and for the technical claims made here; use of AI tools is not a guarantee of correctness, security, or completeness.

This autonomous methodological bundle uses exclusively synthetic data and has not been validated in real enterprise environments. Embedding retrieval and AI benchmarks are not validated. It does not certify the security of the commercial Memoracta product and does not demonstrate production readiness or authorize production use. A human must verify evidence and independently approve any operational decision.

## License scope

The Python regression helper and its tests are licensed under MIT. The original documentation and synthetic JSON fixtures are licensed under CC BY 4.0. See [LICENSES.md](LICENSES.md) for the exact file scope and exclusions. These copyright licenses do not grant rights to the Memoracta name or mark, the commercial product, or its source code.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md). Do not submit customer tickets, logs, personal data, credentials, or confidential operational details.

## Security

See [SECURITY.md](SECURITY.md) for reporting guidance. Do not include sensitive data in a public issue.
