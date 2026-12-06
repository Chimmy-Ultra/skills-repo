# data/ — numbers behind the figures (all computed by verify/*.py; do not hand-edit)

| file | used on | content |
|---|---|---|
| c1_dollar_gamma.json | c0-2 (right panel), c1-3 | dollar gamma Γ·S² of one option, K=100, T=0.25y, σ=20% |
| c2_strip_flat.json | c2-2 | 1/K²-weighted dollar-gamma bumps per strike (`bumps`), their sum (`total`, ≈1), `show_strikes` |
| c3_strip_contrib.json | c0-2 (left panel: `strikes`,`vol`), c3-5 (`buckets`) | schematic smile, per-strike share of VIX² |
| c4_jensen.json | c4-4 table | lognormal example |
| c5_ou_curves.json | c5-1 | one-factor curves (schematic) |
| c5_exp_vs_pow.json | (optional) c5-2 | fitted exponential and power-law shapes |
| c5_events.json | c5-3, c5-4, c5-6 | 12 spike events: `date, spot, pre, f1, f1_dte, f2, f2_dte, t50, t25, ex[0..120], path`; `median_ex`; `fit` |
| zl_curves.json, zl_convexity.json | part 2 (ch7–8) | Zhu–Lian formula outputs |

Rules for charts: no dual axes; mark schematic charts 「示意圖」; real-data charts carry the source line from the content file.

## Part 2 files
| file | used on | content |
|---|---|---|
| zl_curves.json | c7-5 | Zhu–Lian exact futures curve at VIX 15.63 (`calm`) and 40 (`stress`), SV parameters of the paper's Table II; pairs (days, price) |
| zl_convexity.json | c8-1 | rows (sigma_V, exact, sqrt(E[VIX²]), second-order approx), 1-year contract, VIX 15.63 |
| zl_table4.json | c8-3 | pricing errors from the paper's Table IV |
| pa_oos_ladder.json | c9-1, c10-5 | Paper A out-of-sample RMSE by test year and weighted totals |
| pa_loadings.json | c10-3 | B(τ), C(τ) and an example humped curve |
| pa_example_curve.json | c9-3 | the 7-point curve of 2020-06-03 |
| nov_oos.json | c11-7 | November model out-of-sample errors by year and pooled |
| nov_window_dec2017.json | c11-1 | the 30 days of one settlement window, each marked 交易日／週末／休市 |
| nov_params.json | c11-6, c11-8 | half-lives, weights, shape re-test shares |

Images (his own research figures; upload as assets, show with object-fit:contain on a white card): `img/zhu_vix_compare.png` (c8-5), `img/nov_fig2_holiday_by_rank.png` (c11-3), `img/nov_fig1_example_curves.png` (c11-4).
