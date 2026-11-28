# Book Reader — Python Text-to-Speech

A small Python command-line application that reads a UTF-8 text file aloud using the `pyttsx3` text-to-speech library.

## Features

- Reads UTF-8 text files.
- Converts text into speech using the local `pyttsx3` engine.
- Supports configurable speech rate and volume.
- Reports missing, unreadable, and empty input files.

## Requirements

- Python 3
- `pyttsx3`

Install the dependency:

```bash
python -m pip install pyttsx3
```

## Run

From the repository root:

```bash
python file.py path/to/book.txt
```

Optional speech settings:

```bash
python file.py path/to/book.txt --rate 150 --volume 0.8
```

On Windows, for example:

```powershell
python file.py "C:\Users\YourName\Documents\book.txt"
```

## Project structure

```text
book-reader-python/
├── file.py
└── README.md
```

## How it works

1. The command-line parser reads the supplied file path and optional speech settings.
2. The application validates and reads the file as UTF-8.
3. `pyttsx3` initializes the local speech engine and reads the text aloud.

## Current scope

This is a learning project demonstrating file handling, command-line arguments, input validation, and text-to-speech. Very large text files may take time to read because the current version sends the full text to the speech engine in one operation.

## Possible next improvements

- Read long documents in smaller sections.
- Add voice selection where supported by the operating system.
- Add automated tests for file validation and argument handling.

## License

No license has been specified yet. Contact the repository owner before reusing this code.
