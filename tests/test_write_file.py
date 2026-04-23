import unittest

from functions.write_file import write_file


class TestWriteFile(unittest.TestCase):
    def test_write_existing_lorem(self):
        content = "wait, this isn't lorem ipsum"
        res = write_file("calculator", "lorem.txt", content)
        print(res)
        self.assertIn(
            f'Successfully wrote to "lorem.txt" ({len(content)} characters written)',
            res,
        )

    def test_write_new_lorem(self):
        res = write_file(
            "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"
        )
        print(res)
        self.assertIn(
            f'Successfully wrote to "pkg/morelorem.txt" ({len("lorem ipsum dolor sit amet")} characters written)',
            res,
        )

    def test_outside_write(self):
        res = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(res)
        self.assertIn("Error:", res)


if __name__ == "__main__":
    unittest.main()
