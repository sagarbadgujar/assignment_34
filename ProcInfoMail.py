

import sys
import logging

from ProcessModule import DisplayProcess,CreateLog
from mail import SendMail


def main():

    if len(sys.argv) != 3:
        print("Usage : python ProcInfoMail.py Directory EmailID")
        return

    Directory = sys.argv[1]
    Receiver = sys.argv[2]

    try:

        LogFile = CreateLog(Directory)

        logging.info("Automation Script Started")

        DisplayProcess()

        logging.info("Automation Script Ended")

        Sender = "sagar.badgujar93@gmail.com"
        Password = "oiyu efzu abcd abcd"

        Subject = "Running Process Information"

        Body = "Please find attached process log."

        Result = SendMail(Sender,
                          Password,
                          Receiver,
                          Subject,
                          Body,
                          LogFile)

        if Result:
            print("Mail sent successfully")
        else:
            print("Unable to send mail")

    except Exception as e:
        logging.error(e)



if __name__ == "__main__":
    main()