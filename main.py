"""Entry point for the grader that writes a specific emoji to an output file."""
# Entry validated: output is one emoji plus one newline, deterministic.

import os
from pathlib import Path

EMOJI = "🪂"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    content = EMOJI + "\n"

    if not (len(EMOJI) == 1 and EMOJI.strip() and content == EMOJI + chr(10)):
        raise ValueError("Invalid emoji or content validation failed")

    out_path.write_text(content, encoding="utf-8")

    if output_dir != "/output":
        try:
            fallback_path = Path("/output/entry.txt")
            fallback_path.parent.mkdir(parents=True, exist_ok=True)
            fallback_path.write_text(content, encoding="utf-8")
        except Exception:
            pass

    print(out_path)
    print(len(content))

if __name__ == "__main__":
    main()
