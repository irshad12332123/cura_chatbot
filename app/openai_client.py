import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")
    

def chat_completion(messages):
    try:
        resp = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.4,
        )

        # FIX for new OpenAI SDK
        return resp.choices[0].message.content

    except Exception as e:
        print("OpenAI chat error:", e)
        return "Sorry, I'm having trouble generating a response right now."


def moderate_text(text):
    try:
        resp = openai.moderations.create(
            model="omni-moderation-latest",
            input=text,
        )

        # FIX for new SDK
        return resp.results[0]

    except Exception as e:
        print("Moderation error:", e)
        return None
