from server_communication.Sender import *

sender = Sender()

while True:
    text = input("Enter your input: ")
    sender.send_text(text)