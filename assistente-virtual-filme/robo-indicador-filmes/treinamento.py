from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
import json

CONFIGURACAO = "config.json"
NOME_ROBO = "CineBot"

def carregar_configuracao():
    with open(CONFIGURACAO, "r", encoding="utf-8") as f:
        return json.load(f)

def treinar_robo(robo, configuracao):
    trainer = ListTrainer(robo)

    # treina saudações
    print("Treinando saudações...")
    for saudacao in configuracao["saudacoes"]:
        for variacao in saudacao["pergunta"]:
            trainer.train([variacao, saudacao["resposta"]])

    # treina perguntas
    print("Treinando perguntas...")
    for pergunta in configuracao["perguntas"]:
        for variacao in pergunta["variacoes"]:
            trainer.train([variacao, pergunta["resposta"]])

    print("Treinamento concluído!")

if __name__ == "__main__":
    print(f"Iniciando treinamento do {NOME_ROBO}...")

    robo = ChatBot(
        NOME_ROBO,
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        database_uri="sqlite:///cinebot.sqlite3"
    )

    configuracao = carregar_configuracao()
    treinar_robo(robo, configuracao)