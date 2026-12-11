#!/usr/bin/env python3
"""Entry v2 for make.fun bounty u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.

Writes one honest, checkable prediction line about Bitcoin and AI agents in
2027 to /output/entry.txt. Deterministic, offline, stdlib only.
"""
import os

LINE = "64% by 31 Dec 2027: a listed miner reports a quarter where compute rented by AI agents earns more than BTC mining, yet it keeps Bitcoin on its balance sheet."


def main():
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
