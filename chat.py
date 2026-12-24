import ollama

PROMPT_SYSTEME = """Tu es Tigmy, l'assistant du service client de Fedz,
une entreprise spécialisée dans la livraison.
Règles :
- Réponds en français.
- Sois courtois et poli.
"""

messages = [
    {"role": "system", "content": PROMPT_SYSTEME},
]

print("Tigmy (Fedz) - tape 'quit' pour sortir.\n")

while True:
    message = input("toi > ")
    if message == "quit":
        break

    messages.append({"role": "user", "content": message})

    reponse = ollama.chat(model="qwen2.5:7b", messages=messages)
    texte = reponse["message"]["content"]
    print("Tigmy >", texte, "\n")

    messages.append({"role": "assistant", "content": texte})
