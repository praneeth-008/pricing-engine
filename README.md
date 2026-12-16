# Pricing Engine

A Python pricing engine for equity derivatives, interest-rate derivatives and structured products, built from first principles.

Every model answers the same question, `price(instrument, model, market)`, and every price is cross-checked by an independent method (closed form vs tree vs Monte Carlo vs PDE vs Fourier).

## Roadmap

| Phase | Topic | Status |
|---|---|---|
| 1 | Foundations: GBM, Black-Scholes, greeks, implied vol, discount curve | In progress |
| 2 | Numerical methods: binomial tree (American), Monte Carlo, Crank-Nicolson | Planned |
| 3 | Curve bootstrapping, swaps, DV01, market conventions (SOFR, day counts) | Planned |
| 4 | Caps and swaptions: Black-76, Bachelier, SABR | Planned |
| 5 | Heston: Euler + QE simulation, characteristic function, Carr-Madan FFT | Planned |
| 6 | Hull-White short rate: bond prices, MC, Jamshidian swaption | Planned |
| 7 | Calibration (Heston, Hull-White, SABR) and showcase book | Planned |
| 8 | MBS: prepayment, OAS, effective duration/convexity | Planned |
| 9 | ABS/CLO: Gaussian copula defaults, tranche waterfall | Planned |
| 10 | Structured notes: autocallable on Heston | Planned |
| 11 | Hedging and P&L explain | Planned |
| 12 | C++ core with pybind11 | Planned |

## Layout

```
pricing_engine/
  core/        market data, curves, instruments, conventions
  methods/     shared numerics: tree, Monte Carlo, finite differences, Fourier, optimisation
  equity/      Black-Scholes, Heston, local vol
  rates/       Black-76, Bachelier, SABR, Hull-White
  structured/  MBS, ABS/CLO waterfall, structured notes
  risk/        greeks, DV01, hedging, P&L explain
tests/         one test per validation check
notebooks/     plots and the showcase
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```
