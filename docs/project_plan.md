# Project plan

**Question:** Do return signals still make money after realistic costs, on data they were not tuned on?

1. Do liquid US stocks keep drifting after earnings news?
2. How much survives fees, spread, market impact and multiple-testing correction?
3. Does the same code give sensible results on crypto perpetual futures?

**Time:** about 18 weeks at 15 hours a week, then at least 12 weeks of paper trading. The web app is extra.

**Rule:** one unit = one branch = one pull request. A "no effect" result is valid.

## Progress

- [x] Setup
- [ ] 0. Pre-registration
- [ ] 1. Equity data
- [ ] 2. Signals and testing
- [ ] 3. Models
- [ ] 4. Portfolio and costs
- [ ] 5. Crypto study
- [ ] 6. Holdout and report
- [ ] 7. Paper trading
- [ ] 8. Web app
- [ ] 9. Research memo and wrap-up
- [ ] 10. Tearsheet for networking
- [ ] 11. Finance interview practice

## Units

File names are a starting plan and may change as the code grows.

### 0. Pre-registration (`preregistration`)
- **Do:** write hypotheses, metrics, and the holdout (latest 12 months of each dataset) with exact dates.
- **Output:** `docs/preregistration.md`
- **Done when:** committed before looking at any returns.

### 1. Equity data (`equity-data`)
- **Do:** load SEC filings and daily prices. Match companies to tickers. Pick about 1,000 liquid stocks monthly, from about 2012, using only past data. Start with 200 companies.
- **Output:** `src/fetch_sec.py`, `src/fetch_prices.py`, `src/security_map.py`, `src/universe.py`, `tests/test_data.py`, `docs/data_sources.md`
- **Done when:** sampled values match the filings, and missing delisted stocks are counted.

### 2. Signals and testing (`signals`)
- **Do:** earnings surprise and announcement reaction, with momentum and reversal as controls. Use data only after it was public and trade no sooner than the next session.
- **Output:** `src/signals.py`, `src/harness.py`, `src/trial_log.py`, `tests/test_harness.py`, `reports/trial_log.csv`
- **Done when:** a deliberately leaked signal is caught and a random one shows nothing.

### 3. Models (`models`)
- **Do:** compare a linear baseline with ridge regression and gradient boosting, walk-forward.
- **Output:** `src/models.py`, `src/walk_forward.py`, `tests/test_models.py`, `reports/model_comparison.md`
- **Done when:** a model is kept only if it beats the baseline out of sample.

### 4. Portfolio and costs (`portfolio-costs`)
- **Do:** dollar-neutral portfolio with position, sector, beta and turnover limits. Include commissions, spread, market impact and borrow costs. Estimate capacity.
- **Output:** `src/portfolio.py`, `src/costs.py`, `tests/test_costs.py`, `reports/net_results.md`
- **Done when:** net returns reconcile with trade-level costs.

### 5. Crypto study (`crypto`)
- **Do:** USDT perpetuals from Binance, including delisted ones. Test funding carry, momentum, reversal and order flow, with funding costs.
- **Output:** `src/fetch_binance.py`, `src/crypto_adapter.py`, `src/crypto_signals.py`, `tests/test_crypto_adapter.py`, `reports/crypto_results.md`
- **Done when:** the core testing code is unchanged.

### 6. Holdout and report (`report`)
- **Do:** freeze the code, open the holdout once, write up.
- **Output:** `src/run_holdout.py`, `reports/final_report.md`, `reports/summary.md`
- **Done when:** all trials and failures are reported.

### 7. Paper trading (`paper-trading`)
- **Do:** log signals before outcomes are known, for at least 12 weeks.
- **Output:** `src/paper_trade.py`, `tests/test_paper_trade.py`, `reports/paper_log.csv`
- **Done when:** results are compared with backtest expectations.

### 8. Web app (`web-app`, one branch per feature)
Can start after unit 4.
- **Do:** API, database, cost forms, charts, login for paper trading notes, deployment.
- **Output:** `api/main.py`, `api/database.py`, `api/models.py`, `api/auth.py`, `web/index.html`, `web/css/style.css`, `web/js/app.js`, `tests/test_api.py`, a live link
- **Done when:** tests pass and someone else can use it.
- **Limits:** forms change cost assumptions only, never tune signals. No holdout results before unit 6. Publish results, not raw data.

### 9. Research memo and wrap-up (`memo`)
- **Do:** write a short memo: what was tested, what survived costs, how confident I am, main risks, and whether to use, keep testing or drop each signal. Finish the README and fill in resume bullets from real results.
- **Output:** `reports/research_memo.md`, `README.md`, `docs/resume_bullets.md`
- **Done when:** the decision is clear and someone else can rerun the work.

### 10. Tearsheet for networking (`tearsheet`)
- **Do:** summarise the project in 1 to 2 PDF pages: question, method, results before and after costs, two or three charts, limits, my contribution and the repo link.
- **Output:** `reports/signals_tearsheet.pdf`
- **Done when:** the main result is clear in 30 seconds, numbers match the report, it says it is a student project and not investment advice, and someone has proofread it.

### 11. Finance interview practice (`interview-prep`)
- **Do:** ask Claude to build a mock interview screen where I type answers. Wrong or weak answers show an explanation, and missed questions come back.
- **Topics:** returns and risk, Sharpe ratio, information coefficient, factors and momentum, look-ahead and survivorship bias, walk-forward and multiple testing, ridge and gradient boosting, transaction costs and capacity, market and beta neutrality, funding rates and perpetuals, and defending my own results.
- **Output:** `interview/`
- **Done when:** I can answer each topic aloud without notes.

## Risks

| Risk | Response |
|---|---|
| Missing delisted stocks | Use liquid names, count gaps, test sensitivity |
| Data cleanup takes too long | Start small, then widen |
| Too much scope | Drop gradient boosting first, then shorten crypto. Keep the web app small |
