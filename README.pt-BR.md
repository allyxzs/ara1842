<p align="center"><img src="assets/demo.gif" alt="ARA 1842 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1842 logo" width="120"></p>

# ARA 1842 — Calculadora de Passe de Transporte Público

**Passe vs bilhetes avulsos: o ponto exato de equilíbrio em viagens e quanto você economiza por mês.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1842/actions/workflows/ci.yml/badge.svg)

## O que faz

Transit pass vs single tickets break-even calculator. Roda inteiramente na sua máquina (só 127.0.0.1), só biblioteca padrão, zero dependências, sem nuvem, sem telemetria. Interface trilíngue EN (padrão) / PT / ES com preferência salva; READMEs nos três idiomas.

- Encoste o cartão de transporte
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 1842](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Python, standard library only.

```bash
./bin/ara1842 demo
./bin/ara1842 calculate exemplo/fare.json
./bin/ara1842 grafico assets/grafico.svg
./bin/ara1842 serve   # http://127.0.0.1:18420
make check
```

## Demo determinística

```text
ARA 1842 — Public Transit Pass Calculator (demo, 2026-12-18)
- 2/wk                   2 rides/week · pay-as-you-go 41.60 vs pass 230.00 · singles save 188.40
- 4/wk                   4 rides/week · pay-as-you-go 83.20 vs pass 230.00 · singles save 146.80
- 6/wk                   6 rides/week · pay-as-you-go 124.80 vs pass 230.00 · singles save 105.20
- 8/wk                   8 rides/week · pay-as-you-go 166.40 vs pass 230.00 · singles save 63.60
- 10/wk                  10 rides/week · pay-as-you-go 208.00 vs pass 230.00 · singles save 22.00
- 14/wk                  14 rides/week · pay-as-you-go 291.20 vs pass 230.00 · pass saves 61.20
44 rides · pay-as-you-go 228.80 vs pass 230.00 · break-even 45 rides/pass · verdict: single tickets (savings -1.20)
```

## Entrada de exemplo

[`exemplo/fare.json`](exemplo/fare.json) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1842","porta":18420}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/calculate` | analisa seu JSON (mesmo formato do exemplo) |

## Testes

```bash
make check   # tests (incl. EN/PT/ES coverage) + demo + chart diff
```

## Privacidade

Seus dados nunca saem da máquina: o servidor escuta só em 127.0.0.1 e não faz requisições externas.

## Limites honestos

Tarifas, regras de integração e validade do passe variam por cidade e mudam: confirme com a autoridade de transporte.

## Licença

MIT — veja [LICENSE](LICENSE).
