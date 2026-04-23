import unittest

from functions.get_file_contents import get_file_contents


class TestGetFileContents(unittest.TestCase):
    def test_lorem_20k(self):
        res = get_file_contents("calculator", "lorem.txt")
        self.assertEqual(
            10000 + len('[...File "lorem.txt" truncated at 10000 characters]'), len(res)
        )
        self.assertTrue(
            res.endswith('[...File "lorem.txt" truncated at 10000 characters]')
        )

    def test_read_main(self):
        res = get_file_contents("calculator", "main.py")
        print(res)
        self.assertIn("def main():", res)

    def test_read_calc_pkg(self):
        res = get_file_contents("calculator", "pkg/calculator.py")
        print(res)
        self.assertIn("def _apply_operator(self, operators, values):", res)

    def test_rejects_paths_outside_working_dir(self):
        cases = [
            (
                "/bin/cat",
                'Error: Cannot read "/bin/cat" as it is outside the permitted working directory',
            ),
            (
                "pkg/not_found.py",
                'Error: File not found or is not a regular file: "pkg/not_found.py"',
            ),
        ]
        for file, expected in cases:
            with self.subTest(file=file):
                result = get_file_contents("calculator", file)
                print(result)
                self.assertEqual(expected, result)


if __name__ == "__main__":
    unittest.main()
