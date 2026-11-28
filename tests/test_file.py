import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import file as book_reader


class ReadTextFileTests(unittest.TestCase):
    def test_reads_utf8_text(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "book.txt"
            path.write_text("Hello, नमस्ते!", encoding="utf-8")
            self.assertEqual("Hello, नमस्ते!", book_reader.read_text_file(path))

    def test_missing_file_raises_file_not_found(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.txt"
            with self.assertRaises(FileNotFoundError):
                book_reader.read_text_file(path)

    def test_directory_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                book_reader.read_text_file(Path(directory))

    def test_empty_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.txt"
            path.write_text("", encoding="utf-8")
            with self.assertRaises(ValueError):
                book_reader.read_text_file(path)


class SpeechTests(unittest.TestCase):
    @patch("file.pyttsx3.init")
    def test_speak_text_configures_engine_and_speaks(self, init_mock):
        engine = Mock()
        init_mock.return_value = engine

        book_reader.speak_text("Sample text", rate=155, volume=0.7)

        engine.setProperty.assert_any_call("rate", 155)
        engine.setProperty.assert_any_call("volume", 0.7)
        engine.say.assert_called_once_with("Sample text")
        engine.runAndWait.assert_called_once()
        engine.stop.assert_called_once()

    @patch("file.pyttsx3.init")
    def test_volume_is_clamped(self, init_mock):
        engine = Mock()
        init_mock.return_value = engine

        book_reader.speak_text("Sample text", volume=1.5)

        engine.setProperty.assert_any_call("volume", 1.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
