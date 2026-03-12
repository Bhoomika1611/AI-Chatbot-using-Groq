from groq import Groq
client= Groq(api_key="GROQ_API_KEY")

messages=[
    {
    "role":"system",
    "content":"You are a helpful ai programmind tutor that explains concepts clearly and gives simple example"
}
]

while True:
    user_input=input("You : ")
    messages.append({"role":"user","content":user_input})
    response=client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )
    reply=response.choices[0].message.content
    print("Ai",reply)
    messages.append({"role":"assistant","content":reply})