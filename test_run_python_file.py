from functions.run_python_file import run_python_file


def test_run_python_file_calculator_main():
    return run_python_file("calculator", "main.py")


def test_run_python_file_calculator_main_args():
    return run_python_file("calculator", "main.py", ["3 + 5"])


def test_run_python_file_calculator_tests():
    return run_python_file("calculator", "tests.py")


def test_run_python_file_main_error():
    return run_python_file("calculator", "../main.py")


def test_run_python_file_main_lorem():
    return run_python_file("calculator", "lorem.txt")


def test_run_python_file_non_existent():
    return run_python_file("calculator", "nonexistent.py")


def main():
    print(test_run_python_file_calculator_main())
    print(test_run_python_file_calculator_main_args())
    print(test_run_python_file_calculator_tests())
    print(test_run_python_file_main_error())
    print(test_run_python_file_main_lorem())
    print(test_run_python_file_non_existent())


if __name__ == "__main__":
    main()
