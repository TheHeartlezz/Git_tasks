import os


def path_construct(programm_folder: str) -> str:
    """Функция конструирует путь к файлу данными"""

    path_madden = os.path.join(programm_folder, 'data', 'names.txt')
    return path_madden
