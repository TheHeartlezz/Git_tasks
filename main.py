import os
from tests.test_case import path_construct
from src.name_processing import name_processing

PROJECT_PATH = os.path.dirname(__file__)
file_path = path_construct(PROJECT_PATH)

# if __name__ == '__name__':
cleared_names = name_processing(file_path)
for name in cleared_names:
    print(name)