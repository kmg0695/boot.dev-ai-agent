import unittest

from functions.run_python_file import run_python_file


class TestRunPythonFile(unittest.TestCase):
    def test_run_calc(self):
        res = run_python_file("calculator", "main.py")
        print(res)
        self.assertIn("STDOUT: Calculator App", res)

    def test_run_calc_ok(self):
        res = run_python_file("calculator", "main.py", ["3 + 5"])
        print(res)
        self.assertIn('"result": 8', res)

    def test_run_calc_tests(self):
        res = run_python_file("calculator", "tests.py")
        print(res)
        self.assertIn("Ran 9 tests in", res)

    def test_run_calc_err(self):
        res = run_python_file("calculator", "../main.py")
        print(res)
        self.assertIn(
            'Error: Cannot execute "../main.py" as it is outside the permitted working directory',
            res,
        )

    def test_run_nonexistent_file(self):
        res = run_python_file("calculator", "nonexistent.py")
        print(res)
        self.assertIn(
            'Error: "nonexistent.py" does not exist or is not a regular file',
            res,
        )

    def test_run_py_only(self):
        res = run_python_file("calculator", "lorem.txt")
        print(res)
        self.assertIn(
            'Error: "lorem.txt" is not a Python file',
            res,
        )


if __name__ == "__main__":
    unittest.main()
