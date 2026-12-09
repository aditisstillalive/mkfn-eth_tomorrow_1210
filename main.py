"""make.fun entry: ETH tomorrow, sharpest price call (trading day 2026-12-10).

Writes a single line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, <= 240 characters, one or two sentences, not blank.

Criteria (ranked): direction + catalyst + exact invalidation; invalidation is
one exact price; one checkable catalyst; one direction, no hedge; the three agree.

Data snapshot (CoinGecko, 2026-12-09 08:35 UTC):
  spot 1,439.60 (24h +0.19%); 24h range 1,403.92 - 1,464.40
  4h lows Dec 8-9: 1,411.70, 1,407.44, 1,403.92 (support shelf ~1,404)
Catalyst: US November CPI, BLS release Thu 2026-12-10 08:30 ET (13:30 UTC).
Context: FOMC decision Wed 2026-12-09 19:00 UTC (hike to 4.00-4.25% priced).

Candidates drafted (pass 1):
 1. Long ETH: a cool Nov CPI Thursday lifts it to $1,480; wrong below $1,403.
 2. ETH tags $1,480 on Dec 10 after the 08:30 ET CPI print; invalid below $1,403.
 3. Short ETH into CPI; invalid above $1,465.
 4. ETH up into Thursday's CPI, invalidation $1,403.
 5. ETH reclaims $1,465 on CPI day; any print under $1,403 kills it.
 6. Long ETH from $1,440 into Dec 10 CPI, target $1,480, stop $1,403.
 7. ETH higher Dec 10 on CPI relief; I'm wrong at $1,403.
 8. ETH holds the $1,404 shelf and runs to $1,480 on Thursday's CPI.
Pick: 2, tightened with the shelf rationale.
"""
import os

# Pass 2: one catalyst only (CPI); FOMC clause cut so direction, catalyst and level agree.
TEXT = (
    "Long ETH: it tags $1,480 on Thu Dec 10 after the 08:30 ET US November CPI release. "
    "Invalidated by any trade below $1,403."
)
LIMIT = 240


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
