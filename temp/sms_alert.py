import smtplib
from email.message import EmailMessage

def email_alert(subject,body,to):
    
    msg = EmailMessage()
    msg.set_content(body)
    
    msg['subject'] = subject
    msg['to'] = to
    
    user = "pavansingh.prime.555@gmail.com"
    password = "tyeh xsng kbcs dysf"
    
    msg['from'] = user
    

    
    server = smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(user,password)
    server.send_message(msg)
    server.quit()

if __name__ == '__main__':
    email_alert("hi","hello world","ucempavan@gmail.com")