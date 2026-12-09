"""AI Shorts formula entry."""

import os

ENTRY = (
    "HOOK LOCK 0-2s: 'My AI farmed a testnet while I slept.' CAPTION LOCK: "
    "one claim per line. RETENTION LOCK: 06:00 alarm, wallet moved; 02:00 "
    "start, 03:30 fail, 05:00 retry; end balance + 'Tomorrow: mainnet?'"
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
