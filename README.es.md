<p align="center"><img src="assets/demo.gif" alt="ARA 1842 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1842 logo" width="120"></p>

# ARA 1842 — Calculadora de Abono de Transporte Público

**Abono vs billetes sueltos: el punto exacto de equilibrio en viajes y cuánto ahorras al mes.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1842/actions/workflows/ci.yml/badge.svg)

## Qué hace

Transit pass vs single tickets break-even calculator. Funciona totalmente en tu máquina (solo 127.0.0.1), solo biblioteca estándar, cero dependencias, sin nube, sin telemetría. Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada; README en los tres idiomas.

- Acerca la tarjeta de transporte
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 1842](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Python, standard library only.

```bash
./bin/ara1842 demo
./bin/ara1842 calculate exemplo/fare.json
./bin/ara1842 grafico assets/grafico.svg
./bin/ara1842 serve   # http://127.0.0.1:18420
make check
```

## Demo determinista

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

## Entrada de ejemplo

[`exemplo/fare.json`](exemplo/fare.json) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1842","porta":18420}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/calculate` | analiza tu JSON (mismo formato del ejemplo) |

## Pruebas

```bash
make check   # tests (incl. EN/PT/ES coverage) + demo + chart diff
```

## Privacidad

Tus datos nunca salen de la máquina: el servidor escucha solo en 127.0.0.1 y no hace peticiones externas.

## Límites honestos

Tarifas, reglas de transbordo y validez varían por ciudad y cambian: confirma con tu autoridad de transporte.

## Licencia

MIT — ver [LICENSE](LICENSE).
