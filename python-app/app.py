import logging
import os
import sys

import load_generator
import server

MODES = {"server": server.run, "load-generator": load_generator.run}


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    mode = os.environ.get("APP_MODE", "server")
    if mode not in MODES:
        sys.exit(f"Unknown APP_MODE '{mode}', expected one of: {', '.join(MODES)}")
    MODES[mode]()


if __name__ == "__main__":
    main()
