import pandas as pd

class SimpleAgent:

    def __init__(self):
        self.data_path = "data/vendas.csv"
        self.df = pd.read_csv(self.data_path)

    def total_vendas(self):
        return f"Total: {self.df['valor'].sum()}"

    def media_vendas(self):
        return f"Média: {self.df['valor'].mean()}"

    def menor_valor(self):
        return f"Menor venda: {self.df['valor'].min()}"

    def maior_valor(self):
        return f"Maior venda: {self.df['valor'].max()}"

    def primeira_venda(self):
        return f"Primeira venda: {self.df.iloc[0].to_dict()}"

    def ultima_venda(self):
        return f"Última venda: {self.df.iloc[-1].to_dict()}"

    def run(self, user_input):
        user_input = user_input.lower()

        if "total" in user_input or "vendas" in user_input:
            return self.total_vendas()

        elif "media" in user_input:
            return self.media_vendas()

        elif "menor" in user_input:
            return self.menor_valor()

        elif "maior" in user_input:
            return self.maior_valor()

        elif "primeira" in user_input:
            return self.primeira_venda()

        elif "ultima" in user_input:
            return self.ultima_venda()

        return "Não entendi sua solicitação."