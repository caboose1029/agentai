from functions.get_files_info import get_files_info

test_cases = [
    ["calculator", "."],
    ["calculator", "pkg"],
    ["calculator", "/bin"],
    ["calculator", "../"]
]

for case in test_cases:

    working_dir = case[0]
    directory = case[1]
    results = get_files_info(working_dir, directory)

    if working_dir == ".":
        print("Results for current directory:")
    else:
        print(f"Results for '{working_dir}' directory:")

    print(results, "\n")


