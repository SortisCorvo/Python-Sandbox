def show_messages (SomeMessage):
    for message in SomeMessage:
        print (message, end = "")

def send_messages (SomeMessage):
    sent_messages = []
    for message in SomeMessage:
        print (message)
        sent_messages.append (message)
    return sent_messages

messages = [
    'Hello! ',
    "I'm ",
    "Sortis ",
    "Corvo!\n"
]

show_messages (messages)
print ('\n')

sent_messages = send_messages (messages)

show_messages (messages)
print ('\n')

show_messages (sent_messages)
print ('\n')