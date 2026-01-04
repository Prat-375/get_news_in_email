import smtplib, ssl

def send_email(message):

    host = "smtp.gmail.com"
    port = 465

    username = "prateek.nayak50@gmail.com"
    password = "ppvgcerbzygribco"

    receiver = "prateek.nayak50@gmail.com"
    context = ssl.create_default_context()


    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        print(message)
        server.sendmail(username, receiver, message)
        
if __name__ == '__main__':
    send_email("Hello, how are you?")
