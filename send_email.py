import smtplib, ssl

def send_email(message, data):

    host = data["host"]
    port = data["port"]

    username = data["username"]
    password = data["password"]

    receiver = data["username"]
    context = ssl.create_default_context()


    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)
        
if __name__ == '__main__':
    send_email("Hello, how are you?")
