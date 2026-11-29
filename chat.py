import ollama

messages = [{"role": "user", "content": "Bonjour, qui es-tu ?"}]
reponse = ollama.chat(model="qwen2.5:7b", messages=messages)
print(reponse["message"]["content"])
