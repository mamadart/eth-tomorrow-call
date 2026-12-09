"""Emit the ETH tomorrow price call stored in entry.txt."""

from pathlib import Path


def load_call() -> str:
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    return raw.strip()


def publish(call: str) -> Path:
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(call + "\n", encoding="utf-8")
    return target


def main() -> None:
    call = load_call()
    if not call:
        raise SystemExit("entry.txt is empty; nothing to publish")
    written = publish(call)
    print(f"Published {len(call)} characters to {written}")


if __name__ == "__main__":
    main()
