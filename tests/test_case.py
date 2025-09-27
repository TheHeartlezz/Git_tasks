import os
from src.name_processing import name_processing

def path_construct(programm_folder):

    path_madden = os.path.join(programm_folder, 'data', 'names.txt')
    return path_madden
