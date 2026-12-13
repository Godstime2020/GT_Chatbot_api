import requests
from urllib.parse import quote

print ("Hello my name is GT, Merry Christmas!")

print("Ask the AI anything.")

while True:
    question = input("You: ")

    response = requests.get("https://text.pollinations.ai/" + quote(question))

    print("AI:", response.text)
    print()