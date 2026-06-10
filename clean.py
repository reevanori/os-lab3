import os
import argparse


parser = argparse.ArgumentParser(
    description="Пошук порожніх файлів і директорій"
)

parser.add_argument(
    "path",
    nargs="?",
    default="."
)

parser.add_argument(
    "--delete-files",
    action="store_true",
    help="Видалити порожні файли"
)

parser.add_argument(
    "--delete-dirs",
    action="store_true",
    help="Видалити порожні директорії"
)

args = parser.parse_args()


for root, dirs, files in os.walk(args.path):

    for file in files:

        file_path = os.path.join(root, file)

        if os.path.getsize(file_path) == 0:

            print(f"Порожній файл: {file_path}")

            if args.delete_files:
                os.remove(file_path)
                print(f"Файл видалено: {file_path}")


for root, dirs, files in os.walk(
    args.path,
    topdown=False
):

    for directory in dirs:

        dir_path = os.path.join(root, directory)

        if len(os.listdir(dir_path)) == 0:

            print(f"Порожня директорія: {dir_path}")

            if args.delete_dirs:
                os.rmdir(dir_path)
                print(f"Директорію видалено: {dir_path}")