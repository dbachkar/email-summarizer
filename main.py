import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv(r"D:\email_summarizer\.env")
client= Groq(api_key= os.getenv("GROQ_API_KEY"))

def summarize(text):
    response=client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": f"Summarize this in 3 to 5 bullet points: {text}"}
        ]
    )
    return response.choices[0].message.content

def draft_reply(summary):
    res=client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": f"You are the recipient of this email. Draft a concise and professional reply to the sender in 3-4 sentences. No filler phrases, no repetition:\n{summary}"}
        ]
    )
    return res.choices[0].message.content

def read_email():
    with open("email.txt", "r") as file:
        text=file.read()
    summary=summarize(text)
    reply=draft_reply(summary)
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write("SUMMARY:\n" + summary + "\n\nSUGGESTED REPLY:\n" + reply)
    print("Output saved to output.txt")

if __name__=="__main__":
    read_email()

