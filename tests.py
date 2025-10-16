import sys
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


info_test_cases = [
    ["calculator", "."],
    ["calculator", "pkg"],
    ["calculator", "/bin"],
    ["calculator", "../"]
]

content_test_cases = [
    ["calculator", "main.py"],
    ["calculator", "pkg/calculator.py"],
    ["calculator", "/bin/cat"],
    ["calculator", "pkg/does_not_exist.py"]
]

write_test_cases = [
    ["calculator", "lorem.txt", "wait, this isn't lorem ipsum"],
    ["calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"],
    ["calculator", "/tmp/temp.txt", "this should not be allowed"]
]

python_test_cases = [
    ["calculator", "main.py"],
    ["calculator", "main.py", ["3 + 5"]],
    ["calculator", "tests.py"],
    ["calculator", "../main.py"],
    ["calculator", "nonexistent.py"],
    ["calculator", "lorem.txt"]
]

def info_test(cases):

    headers = []
    results = []

    for case in cases:

        working_dir = case[0]
        directory = case[1]
        results.append(get_files_info(working_dir, directory))

        if working_dir == ".":
            header.append("Results for current directory:")
        else:
            headers.append(f"Results for '{working_dir}' directory:")

    return headers, results


def content_test(cases):

    results = []

    for case in cases:

        working_dir = case[0]
        file = case[1]

        result = get_file_content(working_dir, file)

        results.append(result)

    return results


def write_test(cases):

    results = []

    for case in cases:

        working_dir = case[0]
        file = case[1]
        text = case[2]

        result = write_file(working_dir, file, text)

        results.append(result)

    return results


def python_test(cases):

    results = []

    for case in cases:

        working_dir = case[0]
        file = case[1]

        if len(case) == 3:
            args = case[2]
        else:
            args = []

        result = run_python_file(working_dir, file, args)

        results.append(result)

    return results


def lorem_test():

    return get_file_content("calculator", "lorem.txt")


def main():

    test = "python"

    if len(sys.argv) == 2:
        test = sys.argv[1]

    if test == "info":
        headers, results = info_test(info_test_cases)

        for i in range(len(headers)):

            print(headers[i])
            print(results[i])
            print("\n")

    if test == "lorem":

        result = lorem_test()
        print(result)

    if test == "content":

        results = content_test(content_test_cases)

        for result in results:
            print(result)

    if test == "write":

        results = write_test(write_test_cases)

        for result in results:
            print(result)

    if test == "python":

        results = python_test(python_test_cases)

        for result in results:
            print(result)
            print("\n")


if __name__ == "__main__":
    main()
