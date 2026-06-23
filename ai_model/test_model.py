# ai_model/test_model.py

from ai_model.classifier import MessageClassifier

classifier = MessageClassifier()

messages = [
    "Hello buddy",
    "My bank password is 1234",
    "Transfer money immediately",
    "Let's meet tomorrow"
]

for msg in messages:
    result = classifier.predict(msg)
    print(f"{msg} → {result}")