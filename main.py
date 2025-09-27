# import os
# from tests.test_case import path_construct
# from src.name_processing import name_processing
#
# PROJECT_PATH = os.path.dirname(__file__)
# file_path = path_construct(PROJECT_PATH)
def name_processing(file_name: str) -> list:
    """Фунция получает имя файла в качестве аргумента и возвращает
    список имен"""
    cleared_name_list = []
    with open("data/" + file_name, 'r', encoding='utf-8') as raw_names_file:
        raw_names_list = raw_names_file.read().split()
        for raw_names in raw_names_list:
            cleared_name = ""
            for symbol in raw_names:
                if symbol.isalpha():
                    cleared_name += symbol
            if cleared_name.isalpha():
                cleared_name_list.append(cleared_name)
    return cleared_name_list


if __name__ == "__main__":
   cleared_names = name_processing("names.txt")
   for name in cleared_names:
       print(name)
