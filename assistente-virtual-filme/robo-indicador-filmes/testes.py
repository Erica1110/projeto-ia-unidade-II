from chatterbot import ChatBot
from treinamento import treinar_robo, carregar_configuracao, NOME_ROBO
import unittest

def criar_robo_teste():
    robo = ChatBot(
        NOME_ROBO + "_teste",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        database_uri="sqlite:///cinebot_teste.sqlite3"
    )
    configuracao = carregar_configuracao()
    treinar_robo(robo, configuracao)
    return robo, configuracao

class TesteSaudacoes(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.robo, cls.configuracao = criar_robo_teste()

    def _testar_saudacao(self, pergunta):
        resposta = str(self.robo.get_response(pergunta))
        self.assertIsNotNone(resposta, f"Pergunta: '{pergunta}' não gerou resposta.")
        self.assertGreater(len(resposta), 0, f"Pergunta: '{pergunta}' gerou resposta vazia.")

    def test_saudacoes(self):
        for saudacao in self.configuracao["saudacoes"]:
            for variacao in saudacao["pergunta"]:
                self._testar_saudacao(variacao)


class TestePerguntas(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.robo, cls.configuracao = criar_robo_teste()

    def _testar_pergunta(self, pergunta):
        resposta = str(self.robo.get_response(pergunta))
        self.assertIsNotNone(resposta, f"Pergunta: '{pergunta}' não gerou resposta.")
        self.assertGreater(len(resposta), 0, f"Pergunta: '{pergunta}' gerou resposta vazia.")

    def test_perguntas(self):
        for pergunta in self.configuracao["perguntas"]:
            for variacao in pergunta["variacoes"]:
                self._testar_pergunta(variacao)


if __name__ == "__main__":
    unittest.main()