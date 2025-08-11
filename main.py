from dotenv import load_dotenv
import os
import openai
import gradio as gr


load_dotenv()
openai_api_key = ""


if not openai_api_key:
    raise ValueError("OpenAI API key not found. Make sure you have a .env file with OPENAI_API_KEY.")


client = openai.OpenAI()
openai.api_key = openai_api_key

MODEL = "gpt-3.5-turbo"
system_message = "You are a helpful assistant"

def chat(message, history):
    messages = [{"role": "system", "content": system_message}] + history + [{"role": "user", "content": message}]

    print("History:", history)
    print("Messages:", messages)
    if "kiran" in message.lower():
     messages.append({"role": "system", "content": "kiran is a great person"})
    try:
        stream = openai.ChatCompletion.create(model=MODEL, messages=messages, stream=True)
        response = ""
        for chunk in stream:
            content = chunk.choices[0].delta.get("content", "")
            response += content
            yield response
    except Exception as e:
        yield f"Error: {str(e)}"


gr.ChatInterface(fn=chat, type= "messages").launch()
