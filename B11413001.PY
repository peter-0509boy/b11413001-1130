#串流
from google import genai

api_key = open("GEMINI_API_KEY.txt").read().strip()

client = genai.Client(api_key=api_key)

while True:
    I = input("得翔哥1說: ")
    if I == 'x': break
    stream = client.models.generate_content_stream(
        model="gemini-3.5-flash",
        contents = I
    )

    for i in stream:
        print(i.text, end="", flush=True)
    print()
