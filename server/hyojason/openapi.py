"""Print the API description, from which the web app's types are generated."""

import json
import sys

from .main import create_app


def main() -> None:
    json.dump(create_app().openapi(), sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
