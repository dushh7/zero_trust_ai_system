# messaging/test_message.py

from messaging.message_handler import MessageHandler

handler = MessageHandler()

# SEND
result = handler.send_message(
    sender="Alice",
    receiver="Bob",
    message="My bank password is 1234"
)

print("SEND RESULT:", result)

# RECEIVE
messages = handler.get_messages("Bob")

print("\nMESSAGES:")
for msg in messages:
    print(msg)