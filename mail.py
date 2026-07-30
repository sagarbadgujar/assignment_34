
import smtplib
from email.message import EmailMessage



def SendMail(Sender, Password, Receiver, Subject, Body, Attachment):

    try:

        msg = EmailMessage()

        msg["From"] = Sender
        msg["To"] = Receiver
        msg["Subject"] = Subject

        msg.set_content(Body)

        with open(Attachment,"rb") as file:
            data = file.read()

        msg.add_attachment(
            data,
            maintype="application",
            subtype="octet-stream",
            filename="ProcessLog.log"
        )

        smtp = smtplib.SMTP_SSL("smtp.gmail.com",465)

        smtp.login(Sender,Password)

        smtp.send_message(msg)

        smtp.quit()

        return True

    except Exception as e:
        print(e)
        return False