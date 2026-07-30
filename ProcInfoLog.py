

import sys
import logging
from ProcessModule import DisplayProcess, CreateLog


def main():

    if len(sys.argv) != 2:
        print("Usage : python ProcInfoLog.py DirectoryName")
        return

    DirectoryName = sys.argv[1]

    try:

        CreateLog(DirectoryName)

        logging.info("Automation Script Started")

        DisplayProcess()

        logging.info("Automation Script Ended")

        print("Log file created successfully")

    except Exception as e:
        logging.error("Error : %s", e)


if __name__ == "__main__":
    main()