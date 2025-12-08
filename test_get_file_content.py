from functions.get_file_content import get_file_content


def test_get_file_content_calculator_lorem():
    return get_file_content("calculator", "lorem.txt")


def test_get_file_content_calculator_main():
    return get_file_content("calculator", "main.py")


def test_get_file_content_calculator_pkg_py():
    return get_file_content("calculator", "pkg/calculator.py")


def test_get_file_content_calculator_bin_cat():
    return get_file_content("calculator", "/bin/cat")


def test_get_file_content_calculator_pkg_not_exist():
    return get_file_content("calculator", "pkg/does_not_exist.py")


def main():
    print(test_get_file_content_calculator_lorem())
    print(test_get_file_content_calculator_main())
    print(test_get_file_content_calculator_pkg_py())
    print(test_get_file_content_calculator_bin_cat())
    print(test_get_file_content_calculator_pkg_not_exist())


if __name__ == "__main__":
    main()
