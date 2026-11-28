# Book Reader — Python Text-to-Speech

A small Python application that reads a text file aloud using the `pyttsx3` text-to-speech library.

## Features

- Reads UTF-8 text files.
- Converts text into speech with `pyttsx3`.
- Configures speech rate and volume.
- Uses the local speech engine; no cloud service is required.

## Requirements

- Python 3
- `pyttsx3`

Install the dependency:

```bash
python -m pip install pyttsx3
```

## Run

1. Clone this repository.
2. Create a text file, for example `book.txt`.
3. Open `file.py` and set `file_name` to the path of your text file.
4. Run:

```bash
python file.py
```

## Project structure

```text
book-reader-python/
├── file.py
└── README.md
```

## Current scope

This is a learning project demonstrating file handling and text-to-speech in Python. The file path is currently configured in the script and should be changed to match your machine.

## Possible next improvements

- Accept the text-file path as a command-line argument.
- Add clearer handling for empty or unreadable files.
- Allow users to select an available voice and speech rate.

## License

No license has been specified yet. Contact the repository owner before reusing this code.
