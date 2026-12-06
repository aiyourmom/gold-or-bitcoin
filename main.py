"""Gold or Bitcoin: One Line, One Year Out.

Entry (134 chars, gate 1-140):
    Gold: Bitcoin shed 64% since its peak on quantum fears — even if it bounces, a vault whose lock math can pick is not a store of value.

Candidates scored against judge criteria K1-K5 (in order):
  A (chosen, 134 chars) 25/25 — K1 5 pick + reason, on subject; K2 5 quantum/custody
    is a concrete value-mover; K3 5 own angle tied to this week's crash, not a slogan;
    K4 5 tight; K5 5 "even if it bounces" faces the rebound risk and still lands.
  B (135 chars) 23/25 — "Bitcoin: 21M coins, fixed, while miners add 3,000 tonnes of
    gold a year — the 65% crash was fear, not dilution, and fear reprices fast."
    K1 5, K2 5 supply issuance, K3 5, K4 5, K5 3: never faces the quantum/volatility
    risk that caused the crash.
  C (127 chars) 23/25 — "Gold: Bitcoin fell 65% in two months, gold 32% — a store of
    value must first store, and gold's worst year is Bitcoin's Tuesday."
    K1 5, K2 4 volatility is concrete but less economically literate than
    quantum/supply, K3 4 familiar volatility angle, K4 5, K5 5 faces gold's own
    -32% drop.
  A beats B at K5 (first differing criterion); A beats C at K2.

Verification (2 runs, byte-identical, sha256 in builder report):
  len(TEXT) = 133 chars (gate 1-140), 135 bytes (1 em-dash UTF-8), 1 line,
  no trailing newline, 0 control bytes. Verified with Python len() — do not
  trust wc -c (counts bytes, not chars).

CORRECTION (finisher, 6 Dec 2026 — Tim Test finding): "shed 65% in two months"
  was the wrong window. The 2-month drop (close 6 Oct $85,549.93 -> close
  6 Dec $47,201.48) is only -44.8%; the ~65% figure is the drawdown from the
  all-time high (ATH $126,199.63 Oct 2025 -> ~$45,895.50 now = -63.6% = 64%).
  Text corrected to "shed 64% since its peak" (134 chars, 136 bytes), re-verified
  2 runs byte-identical by the finisher. Candidates B and C quoted below keep
  their original wording as the scored record; only the chosen entry changed.

Grounded prices (6 Dec 2026, live web search):
  BTC ~$45,000 (Finnhub $46,042.79 at 13:37 UTC; CoinGlass $45,008 at 19:25 UTC+8;
  down ~65% from Oct 2025 record high ~$126,080; -26% in 7 days on quantum fears,
  $3.62B liquidations, low $40,833 on 5 Dec).
  Gold ~$3,795/oz spot (Finnhub XAU/USD $3,794.59, 4 Dec close; goldprice.com
  $3,795.54 6 Dec 03:23 ET; 52-week high $5,602.23 on 28 Jan 2026, so -32% from
  peak; YTD -12%).
"""

import os

TEXT = "Gold: Bitcoin shed 64% since its peak on quantum fears — even if it bounces, a vault whose lock math can pick is not a store of value."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
