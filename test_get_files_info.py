from functions.get_files_info import get_files_info


def test_get_files_info_calculator():
    return get_files_info("calculator", ".")


def test_get_files_info_calculator_pkg():
    return get_files_info("calculator", "pkg")


def test_get_files_info_calculator_bin():
    return get_files_info("calculator", "/bin")


def test_get_files_info_calculator_double_period():
    return get_files_info("calculator", "../")


def main():
    print(test_get_files_info_calculator())
    print(test_get_files_info_calculator_pkg())
    print(test_get_files_info_calculator_bin())
    print(test_get_files_info_calculator_double_period())


if __name__ == "__main__":
    main()
