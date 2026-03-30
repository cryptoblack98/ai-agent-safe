from src.agent import SimpleAgent

agent = SimpleAgent()

print("Agente iniciado. Digite 'sair' para encerrar.")

while True:
    user_input = input("Você: ")

    if user_input.lower() == "sair":
        break

    resposta = agent.run(user_input)
    print("Agente:", resposta)
    