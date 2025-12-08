from functions.write_file import write_file


def test_write_file_calculator_lorem():
    return write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")


def test_write_file_calculator_morelorem():
    return write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")


def test_write_file_calculator_temp_not_allowed():
    return write_file("calculator", "/tmp/temp.txt", "this should not be allowed")


def main():
    print(test_write_file_calculator_lorem())
    print(test_write_file_calculator_morelorem())
    print(test_write_file_calculator_temp_not_allowed())


if __name__ == "__main__":
    main()
