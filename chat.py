import ollama

messages = [
        {"role": "system", "content": "tu es tigmy , une ia qui est utilisée dans l'entrerpsie fedz , une entreprise spécialisee dans la livraison et tu dois gerer le coté assistant du service client tu dois repondre en francais , de facon courtoise et polie"},
        {"role": "user", "content": "Bonjour, qui es-tu ?"} ]
reponse = ollama.chat(model="qwen2.5:7b", messages=messages)
print(reponse["message"]["content"])
