import argparse
from pathlib import Path

import pyttsx3


def read_text_file(file_path: Path) -> str:
    """Read a UTF-8 text file and return its contents."""
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not file_path.is_file():
        raise ValueError(f"Not a file: {file_path}")

    text = file_path.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError("The selected text file is empty.")
    return text


def speak_text(text: str, rate: int = 140, volume: float = 1.0) -> None:
    """Speak text using the local pyttsx3 text-to-speech engine."""
    engine = pyttsx3.init()
    engine.setProperty("rate", rate)
    engine.setProperty("volume", max(0.0, min(1.0, volume)))
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read a UTF-8 text file aloud using offline text-to-speech."
    )
    parser.add_argument("file", type=Path, help="Path to the .txt file to read")
    parser.add_argument("--rate", type=int, default=140, help="Speech rate (default: 140)")
    parser.add_argument(
        "--volume", type=float, default=1.0,
        help="Speech volume from 0.0 to 1.0 (default: 1.0)"
    )
    args = parser.parse_args()

    try:
        content = read_text_file(args.file)
        speak_text(content, rate=args.rate, volume=args.volume)
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"Error: {error}\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
