

import sys
import logging
from ProcessModule import DisplayProcess



def CreateLog():

    logging.basicConfig(
        filename="ProcessLog.log",
        level=logging.INFO,
        format="%(asctime)s : %(message)s",
        filemode="w"
    )


def main():

    if len(sys.argv) != 1:
        print("Usage : python ProcInfo.py")
        return

    try:
        CreateLog()

        logging.info("Automation Script Started")

        DisplayProcess()

        logging.info("Automation Script Ended")

        print("Process information stored in ProcessLog.log")

    except Exception as e:
        logging.error("Error : %s", e)



if __name__ == "__main__":
    main()