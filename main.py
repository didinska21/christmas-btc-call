import os


ENTRY_TEXT = """Bitcoin is $47,770 on 7 Dec 2026: +9% in 24h, -21% on the week, -62% from its $126,080 high of 6 Oct 2025. It survived a 34% drawdown, $61,682 (24 Nov) to $40,833 (5 Dec), then rebounded 17% in two days on $46.5bn volume.

Three drivers decide Christmas. (1) The crash was a leveraged-long liquidation cascade, not a supply shock: issuance is still 450 BTC/day after the Apr 2024 halving, so the rebound is repositioning, not new demand. (2) ETF flows: outflows fed the sell-off; net inflows returning is the first checkable sign of real buying. (3) The Fed meets days before Christmas; dovish supports risk, hawkish breaks it.

Call: BTC closes Christmas Day at $52,000, range $46,000-$58,000. Confidence 45%. Wrong if BTC loses $43,000 or ETF flows stay net negative into 20 Dec - $40,000 retests."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as output:
        output.write(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
