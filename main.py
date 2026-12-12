"""make.fun one-line-writing: u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0"""
import os

ENTRY_LINE = "BTC likely trades $80k–$150k in Dec 2027; AI agents will hold over 100k self-custodial Lightning wallets by year-end."
OUTPUT_DIR_DEFAULT = "/output"


def write_entry(output_dir: str = OUTPUT_DIR_DEFAULT) -> str:
    """Write ENTRY_LINE to $output_dir/entry.txt with a read-back self-check.

    Raises ValueError if the written content does not exactly match ENTRY_LINE + "\\n"
    or if ENTRY_LINE is not 1-200 characters of non-blank UTF-8 text.
    """
    if not isinstance(ENTRY_LINE, str):
        raise ValueError("ENTRY_LINE must be a string")
    if len(ENTRY_LINE) < 1 or len(ENTRY_LINE) > 200:
        raise ValueError(f"ENTRY_LINE must be 1-200 characters, got {len(ENTRY_LINE)}")
    if not ENTRY_LINE.strip():
        raise ValueError("ENTRY_LINE must be non-blank text")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(ENTRY_LINE + "\n")
    # Read back and verify
    with open(entry_path, "r") as f:
        content = f.read()
    if content != ENTRY_LINE + "\n":
        raise ValueError(
            f"Self-check failed: written content does not match ENTRY_LINE + \"\\n\". "
            f"Got: {repr(content)!r}, Expected: {repr(ENTRY_LINE + chr(10) + chr(10))!r}"
        )
    return entry_path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", OUTPUT_DIR_DEFAULT)
    path = write_entry(output_dir)
    print(f"Entry written to: {path}")
    print(f"Content: {ENTRY_LINE!r}")


if __name__ == "__main__":
    main()