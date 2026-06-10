import os
import argparse
from datetime import datetime


parser = argparse.ArgumentParser(
    description="Simple dir utility"
)

parser.add_argument(
    "wd",
    nargs="?",
    default="."
)

parser.add_argument(
    "-a",
    "--all",
    action="store_true"
)

parser.add_argument(
    "-l",
    "--long",
    action="store_true"
)

args = parser.parse_args()

for item in os.listdir(args.wd):

    if not args.all and item.startswith("."):
        continue

    path = os.path.join(args.wd, item)

    if args.long:

        size = os.path.getsize(path)

        modified = datetime.fromtimestamp(
            os.path.getmtime(path)
        ).strftime("%Y-%m-%d %H:%M")

        file_type = "DIR" if os.path.isdir(path) else "FILE"

        print(
            f"{file_type:5} "
            f"{size:10} "
            f"{modified} "
            f"{item}"
        )

    else:
        print(item)