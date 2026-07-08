# test_get_files_info.py
# runs the get_files_info.py file, calling the get_files_info funtion four times
# tests to see if the function works as expected

from functions.get_files_info import get_files_info

print(get_files_info("calculator", "."))
print(get_files_info("calculator", "pkg"))
print(get_files_info("calculator", "/bin"))
print(get_files_info("calculator", "../"))
