[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/sarivenia84-netizen/venia-btc-ai-2027/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/sarivenia84-netizen/venia-btc-ai-2027/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI

This entry predicts two key developments for the end of 2027:

1. **Bitcoin price**: BTC is likely to trade between $80k–$150k by December 2027, reflecting continued institutional adoption and macroeconomic factors.

2. **AI-driven Lightning adoption**: AI agents will hold over 100k self-custodial Lightning wallets by year-end, demonstrating the convergence of cryptocurrency micropayments and autonomous AI systems capable of managing their own funds.

## main.py

The `main.py` script provides the entry submission infrastructure for the make.fun "One Line for 2027: Bitcoin and AI" competition. It defines:

- `ENTRY_LINE`: The competition submission string, keyed to the entry slug `u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0`
- `write_entry(output_dir)`: Writes `ENTRY_LINE` to `$output_dir/entry.txt` with a read-back self-check that raises `ValueError` on mismatch
- `main()`: Resolves the output directory (from `MAKEFUN_OUTPUT_DIR` env var or default `/output`) and runs `write_entry()`, printing the path and entry content

To run: `python3 main.py`

This will write `entry.txt` to `/output/entry.txt` (or wherever `MAKEFUN_OUTPUT_DIR` points), verifying the output matches the expected entry line exactly.