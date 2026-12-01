import unittest
import os
from tasktrackercli.main import create_json_file
from tests.constants import JSON_FILE_PATH
from pathlib import Path


class TestCreateJsonFile(unittest.TestCase):
    def setUp(self) -> None:
        self.JSON_FILE_PATH = JSON_FILE_PATH

    def tearDown(self) -> None:
        del self.JSON_FILE_PATH

    def test_json_file_path_is_path_type(self) -> None:
        self.assertIsInstance(self.JSON_FILE_PATH, Path)

    def test_create_json_file(self) -> None:
        create_json_file(self.JSON_FILE_PATH)
        self.assertEqual(self.JSON_FILE_PATH.exists(), True)
        self.assertEqual(self.JSON_FILE_PATH.read_text(encoding='utf-8'), '[]')
        os.remove(self.JSON_FILE_PATH)
