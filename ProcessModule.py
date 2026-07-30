############################################################
#
# File Name   : ProcessModule.py
# Description : Contains functions related to process
# Author      : Sagar Badgujar
#
############################################################

import psutil
import logging
import os




def DisplayProcess():

    try:
        logging.info("-" * 70)
        logging.info("{:<10} {:<30} {:<25}".format("PID", "Process Name", "Username"))
        logging.info("-" * 70)

        for process in psutil.process_iter(['pid', 'name', 'username']):

            try:
                info = process.info

                logging.info("{:<10} {:<30} {:<25}".format(
                    info['pid'],
                    str(info['name']),
                    str(info['username'])
                ))

            except (psutil.NoSuchProcess,
                    psutil.AccessDenied,
                    psutil.ZombieProcess):
                pass

    except Exception as e:
        logging.error("Error : %s", e)


def SearchProcess(ProcessName):

    Found = False

    try:

        logging.info("-" * 70)
        logging.info("{:<10} {:<30} {:<25}".format("PID","Process Name","Username"))
        logging.info("-" * 70)

        for process in psutil.process_iter(['pid','name','username']):

            try:
                info = process.info

                if info['name'] != None:

                    if info['name'].lower() == ProcessName.lower():

                        logging.info("{:<10} {:<30} {:<25}".format(
                            info['pid'],
                            info['name'],
                            str(info['username'])
                        ))

                        Found = True

            except (psutil.NoSuchProcess,
                    psutil.AccessDenied,
                    psutil.ZombieProcess):
                pass

        if Found == False:
            logging.info("Process '%s' is not running.", ProcessName)

    except Exception as e:
        logging.error("Error : %s", e)        

def CreateLog(DirectoryName):

    if not os.path.exists(DirectoryName):
        os.mkdir(DirectoryName)

    FileName = os.path.join(DirectoryName, "ProcessLog.log")

    logging.basicConfig(
        filename=FileName,
        level=logging.INFO,
        format="%(asctime)s : %(message)s",
        filemode="w"
    )        

    return FileName