from openai import OpenAI
from typing import List, Dict

openai = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

system_message = "You are a helpful, kind, polite, skilled, and obsessive assistant."


def chat(message: str, model: str, history: List[Dict[str, str]]=None):
    if history is None:
        history = []

    history = history[-10:]
    
    messages = (
        [{"role": "system", "content": system_message}]+ history + 
        [{"role": "user", "content": message}]
    )
    try:
        response = openai.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3, 
            stream= True
        )

        for chunk in response:
            content = chunk.choices[0].delta.content
            if content:
                yield content

    except Exception as e:
        raise RuntimeError(f"\n[ERROR]: {str(e)}")