import os


def name_processing(file_name: str) -> list:
    """Фунция получает имя файла в качестве аргумента и возвращает
    список имен"""
    cleared_name_list: list = []
    with open(file_name, 'r', encoding='utf-8') as raw_names_list:
        raw_names_list = raw_names_list.read().split()
        for raw_names in raw_names_list:
            cleared_name = ''
            for symbol in raw_names:
                if symbol.isalpha():
                    cleared_name += symbol
            if cleared_name.isalpha():
                cleared_name_list.append(cleared_name)
    return cleared_name_list