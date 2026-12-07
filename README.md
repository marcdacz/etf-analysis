# ETF backtests

> **The takeaway:** holding finished ahead in most comparisons. Taking profits and buying a dip sometimes helped, but we did not find a trading rule that won across both periods and all five portfolios.

We compared regular ETF investing with profit targets, dip-buying rules and a simple trend rule. Each strategy gets the same money, pays trading costs and uses actual ETF history.

- **Holding finished ahead in all five portfolios from May 2023, and four of five from April 2024.**
- **Buying 15% below the sale value left all five May 2023 accounts waiting in cash.** Other starting dates did lead to buying back.
- **Buying 15% below a later high helped NDQ in the April 2024 test.** It finished behind holding from May 2023, so the starting date matters.
- **The 10-month trend rule finished with less money than holding in both shared periods.** It reduced the biggest falls in some portfolios.

## A quick look at the results

**2 April 2024 to 16 November 2026.** This start gives every portfolio enough history for the trend rule. Each account starts with **A$20,000**, adds **A$1,000 a month** and receives **A$51,000 in total**. Cash earns 0%.

![Final values for all five portfolios, comparing holding, peak-based re-entry and the 10-month trend rule](docs/assets/overview.png)

| Portfolio (weights %) | Hold | 20% exit / 15% peak drop | 10-month trend |
| --- | --- | --- | --- |
| NDQ | $65,879 | $76,323 | $57,438 |
| VAS / VGS (30/70) | $62,696 | $58,858 | $57,032 |
| A200 / BGBL (30/70) | $63,279 | $58,829 | $57,165 |
| A200 / BGBL / NDQ (20/50/30) | $64,055 | $58,620 | $59,815 |
| BGBL / NDQ (70/30) | $65,252 | $57,822 | $60,285 |

All amounts are AUD and include the money added. Values include trading costs and estimated selling costs at the end. Tax is excluded. These accounts start fresh in April 2024; earlier gains are not carried forward.

**There are trade-offs.** NDQ's peak-drop rule ended at **$76,323**, with a biggest recorded fall of **10.9%**, versus **$65,879** and **21.4%** for holding. From May 2023, that rule ended at **$91,234**, below holding's **$96,362**. One good starting date is not enough to call it a better strategy.

## BGBL / NDQ allocation comparison

We also compared three buy-and-hold allocations to test whether increasing Nasdaq-100 exposure improved outcomes. These use the existing backtest engine, actual ETF history, A$20,000 initially, A$1,000 monthly, and the same trading-cost and distribution assumptions. The accounts are **before tax** and cash earns 0%.

### 12 May 2023 to 16 November 2026

Each account received **A$62,000** in total.

| BGBL / NDQ allocation | Final value | Profit | Annualised money-weighted return | Maximum drawdown |
| --- | ---: | ---: | ---: | ---: |
| 70% / 30% | A$92,108 | A$30,108 | 17.7% | −16.0% |
| 50% / 50% | A$93,377 | A$31,377 | 18.4% | −17.4% |
| 30% / 70% | **A$94,584** | **A$32,584** | **19.0%** | **−18.9%** |

The 70%-NDQ allocation finished **A$2,476 ahead** of 30%-NDQ, with a maximum drawdown approximately **2.9 percentage points deeper**.

### 2 April 2024 to 16 November 2026

Each account received **A$51,000** in total.

| BGBL / NDQ allocation | Final value | Profit | Annualised money-weighted return | Maximum drawdown |
| --- | ---: | ---: | ---: | ---: |
| 70% / 30% | A$65,252 | A$14,252 | 14.2% | −16.0% |
| 50% / 50% | A$65,498 | A$14,498 | 14.4% | −17.4% |
| 30% / 70% | **A$65,627** | **A$14,627** | **14.5%** | **−18.9%** |

The 70%-NDQ allocation finished just **A$375 ahead** of 30%-NDQ for this later start, despite the larger observed drawdown. Increasing NDQ exposure therefore improved final values in both tested periods, but the magnitude depended heavily on the start date.

**What this does not establish:** BGBL already includes large US technology companies held by NDQ, so raising NDQ increases concentration rather than adding an independent asset class. BGBL's short live history limits the comparison; these are overlapping historical periods, not independent long-term evidence. Two missing trading sessions may affect reported drawdowns. The study excludes personal tax, inflation and future changes in market leadership.

[Allocation results CSV](results/allocation_comparison.csv) · [Methodology](docs/methodology.md)


## Spaceship Universe vs NDQ: price-only comparison

This separate study compares **Spaceship Voyager Universe Portfolio** with **Betashares NDQ**, including 100% allocations and three mixes. Each scenario starts with **A$20,000**, adds **A$1,000 per month**, and invests contributions according to the stated weights. The allocations are **not periodically rebalanced**. Results are in AUD, before personal tax.

### Full shared history: 15 May 2018 to 2 February 2026

Each scenario received **A$113,000** in contributions.

| NDQ / Universe allocation | Final value | Profit | Annualised money-weighted return | Maximum drawdown |
| --- | ---: | ---: | ---: | ---: |
| **100% / 0%** | **A$241,678** | **A$128,678** | **16.46%** | **−33.0%** |
| 70% / 30% | A$229,274 | A$116,274 | 15.33% | −37.9% |
| 50% / 50% | A$220,997 | A$107,997 | 14.54% | −41.7% |
| 30% / 70% | A$212,752 | A$99,752 | 13.73% | −45.6% |
| 0% / 100% | A$201,580 | A$88,580 | 12.57% | −51.9% |

Over this period, **100% NDQ finished A$40,098 ahead of 100% Universe**, with a smaller measured maximum drawdown. Adding Universe exposure progressively reduced final value in this historical simulation.

### Starting-date sensitivity

The shorter tests start fresh with the same A$20,000 initial amount and A$1,000 monthly contributions; they are **not** continuations of the full-history account.

| NDQ / Universe allocation | Annualised return: 12 May 2023 – 2 Feb 2026 | Annualised return: 2 Apr 2024 – 2 Feb 2026 |
| --- | ---: | ---: |
| 100% / 0% | 19.19% | **12.42%** |
| 70% / 30% | 19.54% | 12.23% |
| 50% / 50% | 19.78% | 12.10% |
| 30% / 70% | 20.01% | 11.97% |
| 0% / 100% | **20.55%** | 12.05% |

Universe led in the May 2023 starting window, while NDQ led in the April 2024 starting window. The windows overlap; these are **not independent tests**.

**Important limitations:** This is a **price-only** comparison: neither fund's cash distributions are included, and Spaceship platform fees are excluded. NDQ transactions use whole units, A$5 brokerage per purchase and 0.05% slippage; Spaceship uses fractional units without brokerage. The Universe NAV series comes from an **unofficial third-party source**, not a verified Spaceship export, and ends on 2 February 2026. Source observations include weekends, so date alignment and execution assumptions require further validation. The study is **not directly comparable** with the distribution-inclusive ETF backtests elsewhere in this README and does not establish future performance.

[Comparison results CSV](results/spaceship_vs_ndq.csv) · [Comparison script](scripts/compare_spaceship.py) · [Source-data fetcher](scripts/fetch_spaceship.py) · [GitHub Actions workflow](.github/workflows/spaceship-comparison.yml)

## NDQ weekly buy-and-hold: buying extra during dips

This separate study starts with **A$0** and buys **A$500 of NDQ each week**. The dip variants add **A$100 in every qualifying week** when the *previous session's closing price* is at least 5%, 10% or 15% below the highest close over the preceding **30 trading sessions**. Purchases execute at the first available trading-session open of the week; there are **no sales**. Distributions are included, with A$5 brokerage per buy and 0.05% slippage. All figures are in AUD, before personal tax.

### Full NDQ history: 2 June 2015 to 16 November 2026

| Weekly strategy | Total contributed | Extra dip weeks | Final value | Investment profit | Annualised money-weighted return | Maximum drawdown |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A$500 DCA only | A$299,500 | 0 | A$969,198 | A$669,698 | 19.26% | −30.96% |
| **DCA + A$100 at −5%** | **A$311,800** | **123** | **A$1,008,026** | **A$696,226** | **19.29%** | **−30.96%** |
| DCA + A$100 at −10% | A$302,400 | 29 | A$977,219 | A$674,819 | 19.27% | −30.96% |
| DCA + A$100 at −15% | A$299,600 | 1 | A$969,542 | A$669,942 | 19.26% | −30.96% |

The −5% rule produced **A$38,828 more final wealth** than baseline DCA, but required **A$12,300 more contributions**. Its **A$26,528 additional investment profit** came with only about **0.03 percentage points** higher annualised money-weighted return. Drawdowns were essentially unchanged. A larger final balance is not, by itself, evidence that the dip timing is better than simply investing the extra cash regularly.

### Shorter-period checks

| Period | DCA-only profit | −5% dip profit | −10% dip profit | −15% dip profit |
| --- | ---: | ---: | ---: | ---: |
| 12 May 2023 – 16 Nov 2026 | A$29,370 | **A$30,213** | A$29,529 | A$29,370 |
| 2 Apr 2024 – 16 Nov 2026 | A$12,770 | **A$13,367** | A$12,917 | A$12,770 |

The −15% condition did not trigger at all in either shorter period. The 30-session rolling-high reference can move lower during prolonged downturns, so this rule is **not** equivalent to a decline from NDQ's all-time high. The periods overlap and are not independent observations. Two missing trading sessions were excluded; the study does not include tax or inflation. A **budget-matched fixed-weekly contribution** comparison would be a useful next test to isolate the value of dip timing.

[Weekly NDQ results CSV](results/ndq_weekly_dip_backtest.csv) · [Backtest script](scripts/ndq_weekly_dip.py) · [GitHub Actions workflow](.github/workflows/ndq-weekly-dip.yml)

## QOZ / NDQ weekly allocation comparison

This study compares Australian equities through QOZ with Nasdaq-100 exposure through NDQ. All five portfolios start with **A$0**, receive **A$500 each week**, buy whole units at the first available session's open, and use cash contributions and paid distributions to move toward target weights without selling. Brokerage is A$5 per purchase and slippage is 0.05%; final wealth includes estimated liquidation costs. Results are nominal AUD, before personal tax and franking credits.

### Full shared history: 2 June 2015 to 16 November 2026

Each portfolio received **A$299,500**.

| QOZ / NDQ (%) | Final value | Profit | Annualised money-weighted return | Maximum drawdown | Annualised volatility | Sharpe (0% cash benchmark) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 / 0 | A$574,336 | A$274,836 | 10.90% | −37.03% | 14.85% | 0.622 |
| 70 / 30 | A$682,232 | A$382,732 | 13.68% | −31.49% | 13.94% | 0.820 |
| 50 / 50 | A$753,498 | A$453,998 | 15.27% | −28.14% | 14.50% | 0.906 |
| 30 / 70 | A$831,096 | A$531,596 | 16.83% | −24.88% | 15.85% | 0.939 |
| 0 / 100 | A$969,178 | A$669,678 | 19.26% | −30.96% | 19.05% | 0.956 |

**100% NDQ** produced the highest final wealth and money-weighted return. **30% QOZ / 70% NDQ** had the smallest recorded maximum drawdown (24.88% versus 30.96% for pure NDQ), with A$138,083 less final wealth, retaining approximately 86% of NDQ's ending balance. **70% QOZ / 30% NDQ** had the lowest annualised volatility, but a slightly deeper maximum drawdown than pure NDQ. Pure QOZ was less volatile than pure NDQ yet suffered a deeper maximum drawdown.

### Market stress: COVID and the 2022 sell-off

Each calendar-year scenario starts fresh, with A$26,500 contributed in 2020 and A$26,000 in 2022. Drawdowns are calculated on a contribution-adjusted daily return index.

| QOZ / NDQ (%) | 2020 profit | 2020 max drawdown | 2022 profit | 2022 max drawdown |
| --- | ---: | ---: | ---: | ---: |
| 100 / 0 | A$3,130 | −36.58% | A$766 | −15.08% |
| 70 / 30 | A$3,026 | −32.10% | −A$740 | −22.16% |
| 50 / 50 | A$3,135 | −28.76% | −A$1,538 | −26.57% |
| 30 / 70 | A$3,234 | −25.35% | −A$2,330 | −30.77% |
| 0 / 100 | A$3,631 | −20.63% | −A$3,259 | −34.23% |

QOZ cushioned the 2022 technology sell-off, while NDQ experienced a smaller drawdown during 2020. Neither fund consistently protected against every type of downturn.

### Recent starting-date sensitivity

Both windows end on 16 November 2026. Accounts start fresh with A$92,500 and A$69,000 in total contributions, respectively.

| QOZ / NDQ (%) | May 2023 final value | May 2023 annualised return | April 2024 final value | April 2024 annualised return |
| --- | ---: | ---: | ---: | ---: |
| 100 / 0 | A$117,589 | 14.00% | A$82,065 | 13.71% |
| 70 / 30 | A$118,770 | 14.60% | A$81,830 | 13.47% |
| 50 / 50 | A$119,778 | 15.11% | A$81,865 | 13.51% |
| 30 / 70 | A$120,505 | 15.48% | A$81,733 | 13.37% |
| 0 / 100 | A$121,870 | 16.16% | A$81,770 | 13.41% |

NDQ led the May 2023 window; QOZ narrowly led the April 2024 window. These overlapping periods are not independent evidence. The full-history return advantage should not be assumed to persist.

**Data and methodology limitations:** The full comparison excludes five unmatched trading sessions, which may affect fills and measured drawdowns. The saved audit records 3,357 QOZ price observations and 26 distribution records, with no discrepancies reported by the implemented Yahoo event comparison. This check is not independent verification of the distribution snapshot or proof of complete event coverage. QOZ's historical index methodology changed, so its full history does not represent a single unchanged index strategy. The QOZ price series is downloaded live; a price hash is recorded but the raw download is not retained by this workflow. The study does not include annual sell-based rebalancing, rolling five- or ten-year windows, inflation, personal tax or franking credits. The zero-rate Sharpe statistic uses the arithmetic mean of daily account returns, not XIRR. The green build confirms execution, not independent financial validation.

Run from the repository root (network access required for QOZ prices):

```sh
PYTHONPATH=. python scripts/qoz_ndq_weekly.py
```

[Results CSV](results/qoz_ndq_weekly.csv) · [Data audit](results/qoz_data_audit.json) · [Distribution snapshot](data/qoz/distributions.csv) · [Backtest script](scripts/qoz_ndq_weekly.py) · [GitHub Actions workflow](.github/workflows/qoz-ndq-weekly.yml)

## Read each backtest

| Backtest | What we learned |
| --- | --- |
| [1. Sell at 15% or 20%, then stay in cash](docs/01-profit-targets/README.md) | Less time in shares meant less money at the end of the May 2023 comparison. |
| [2. Buy back 15% below the sale value](docs/02-fixed-reentry/README.md) | The price rule could leave an account in cash for years. |
| [3. Buy after a 15% fall from the later high](docs/03-peak-reentry/README.md) | More chances to buy back, with results that changed by portfolio and start date. |
| [4. Follow the 10-month trend](docs/04-monthly-trend/README.md) | Some smaller falls, but less money at the end in both shared periods. |

**These results have limits.** Prices are missing for two trading days, which may affect trades and reported losses. Some ETFs have short histories. The tests are before tax and do not tell us what will happen next. [See the assumptions and data limits](docs/methodology.md).

## Run it yourself

Python 3.10+ and `curl` are enough. The saved data for the original tactical study is included, so these commands work offline (the QOZ study above requires a live price download):

```sh
python3 -m unittest discover -s tests -v
python3 -m etf_backtest tactical
python3 -m etf_backtest validate-tactical
```

[Setup, all run commands and outputs](docs/running.md) · [How the tests work](docs/methodology.md)

The saved checks passed **39 tests** and checked **33,940 scenarios** in the latest comparison. The earlier two studies each contain 20,316 scenarios. These studies reuse accounts and periods, so those counts are not independent pieces of evidence.
