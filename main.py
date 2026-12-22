"""Empty Mug, 3 PM: one text (<=160 characters) from an empty desk mug."""

from pathlib import Path

TEXT = (
    "Marcus, 3:04pm. You've lifted me, still empty, to your lips 4 times "
    "since 1:17, twice on camera. Refill me before the 3:30 call. "
    "Your coworkers have noticed."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
