MODEL = "gemma3:4b" #Se establece el modelo a usar

import ollama #Se importa el cliente de Ollama

PROMPT = input("\n>> ") #Se pide el prompt al usuario

#Se crea un bucle para que el usuario pueda interactuar con el modelo
while PROMPT != "exit" and PROMPT != "salir":
    ans = ollama.generate(model=MODEL, prompt=PROMPT)
    print("\n" + ans["response"])
    PROMPT = input("\n>> ")
    
print("¡Hasta luego!")
exit()