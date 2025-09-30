# import os
# from tests.test_case import path_construct
                    cleared_name += symbol
            if cleared_name.isalpha():
                cleared_name_list.append(cleared_name)
    return cleared_name_list


def is_cyrillic(name_item: str) -> bool:
    """Проверка на кириллическость"""
    return bool(re.search("[а-яА-Я]", name_item))


def filter_rus_names(names_list: list) -> list:
    """Фильтрация имен написанных кириллицей"""
    rus_name_list = []
    for name_item in names_list:
        if is_cyrillic(name_item):
            rus_name_list.append(name_item)
    return rus_name_list


def filter_eng_names(names_list: list) -> list:
    """Фильтрация имен написанных латиницей"""
    eng_name_list = []
    for name_item in names_list:
        if not is_cyrillic(name_item):
            eng_name_list.append(name_item)
    return eng_name_list


def save_to_file(file_name: str, data: str) -> None:
    """Запись данных в файл"""
    with open("data/" + file_name, "w", encoding="utf-8") as names_file:
        names_file.write(data)


if __name__ == "__main__":
    cleared_names = name_processing("names.txt")
    # for name in cleared_names:
    #     print(name)
    rus_names = filter_rus_names(cleared_names)
    eng_names = filter_eng_names(cleared_names)
    save_to_file("rus_names.txt", "\n".join(rus_names))
    save_to_file("eng_names.txt", "\n".join(eng_names))
