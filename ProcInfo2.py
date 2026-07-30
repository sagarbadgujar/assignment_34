import sys
import logging
from ProcessModule import SearchProcess

def CreateLog():
    logging.basicConfig(
        filename="ProcessLog.log",
        level=logging.INFO,
        format="%(asctime)s : %(message)s",
        filemode="w"
    )

def main():

    if len(sys.argv) != 2:
        print("Usage : python ProcInfo2.py ProcessName")
        return

    ProcessName = sys.argv[1]

    CreateLog()

    logging.info("Automation Script Started")

    SearchProcess(ProcessName)

    logging.info("Automation Script Ended")

    print("Log created successfully")

if __name__ == "__main__":
    main()