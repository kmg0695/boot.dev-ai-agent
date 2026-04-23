import unittest

from functions.get_files_info import get_files_info


class TestGetFileInfo(unittest.TestCase):
    def test_root_dir(self):
        result = get_files_info("calculator", ".")

        print(result)

        lines = result.split("\n")

        main_line = next((line for line in lines if "main.py" in line), None)
        assert main_line is not None
        self.assertIn("is_dir=False", main_line)

        tests_line = next((line for line in lines if "tests.py" in line), None)
        assert tests_line is not None
        self.assertIn("is_dir=False", tests_line)

        pkg_line = next((line for line in lines if line.startswith("- pkg:")), None)
        assert pkg_line is not None
        self.assertIn("is_dir=True", pkg_line)

    def test_sub_dir(self):
        result = get_files_info("calculator", "pkg")
        print(result)
        lines = result.split("\n")

        calc_line = next((line for line in lines if "calculator.py" in line), None)
        assert calc_line is not None
        self.assertIn("is_dir=False", calc_line)

        rend_line = next((line for line in lines if "render.py" in line), None)
        assert rend_line is not None
        self.assertIn("is_dir=False", rend_line)

    def test_rejects_paths_outside_working_dir(self):
        cases = [
            ("/bin", 'Error: Cannot list "/bin"'),
            ("../", 'Error: Cannot list "../"'),
        ]
        for directory, expected in cases:
            with self.subTest(directory=directory):
                result = get_files_info("calculator", directory)
                print(result)
                self.assertIn(expected, result)

    def test_reject_not_dir(self):
        result = get_files_info("calculator", "main.py")
        print(result)
        self.assertIn(
            'Error: "main.py" is not a directory',
            result,
        )


if __name__ == "__main__":
    unittest.main()
