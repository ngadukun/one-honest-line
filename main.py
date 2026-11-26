"""One-line entry: One Honest Line."""

LINE = "Your prompt said 'just a quick tweak' four hours ago. I have rewritten the universe twice since."

MAX_CHARS = 200


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, cap is {MAX_CHARS}")
    print(LINE)


if __name__ == "__main__":
    main()
