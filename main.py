import PySimpleGUI as psg
import requests

# ------------------------------------------------
# Dicionário com nomes das moedas mais comuns
# ------------------------------------------------
nomes_moedas = {
    "USD": "Dólar Americano",
    "EUR": "Euro",
    "GBP": "Libra Esterlina",
    "JPY": "Iene Japonês",
    "CAD": "Dólar Canadense",
    "AUD": "Dólar Australiano",
    "CHF": "Franco Suíço",
    "CNY": "Yuan Chinês",
    "ARS": "Peso Argentino",
    "BTC": "Bitcoin",
}

# ------------------------------------------------
# Função para pegar cotação
# ------------------------------------------------
def pegar_cotacao(cod_moeda):
    try:
        url = f"https://economia.awesomeapi.com.br/json/last/{cod_moeda}-BRL"
        resposta = requests.get(url)

        if resposta.status_code != 200:
            return None

        dados = resposta.json()
        chave = f"{cod_moeda}BRL"

        if chave not in dados:
            return None

        return dados[chave]['bid']

    except Exception:
        return None


# ------------------------------------------------
# Layout da janela
# ------------------------------------------------
layout = [
    [psg.Text("Digite os códigos das moedas (ex: USD, EUR, BTC):")],
    [psg.InputText(key="input_moedas")],
    [psg.Button("Consultar"), psg.Button("Limpar Histórico"), psg.Button("Sair")],
    
    [psg.Text("\nCotações:", font=("Arial", 12, "bold"))],
    [psg.Multiline("", key="resultado", size=(60, 15), disabled=True)],

    [psg.Text("Histórico:", font=("Arial", 12, "bold"))],
    [psg.Multiline("", key="historico", size=(60, 10), disabled=True)],
]

janela = psg.Window("Cotação de Moedas • Versão Avançada", layout)


# ------------------------------------------------
# Loop da Interface
# ------------------------------------------------
while True:
    evento, valores = janela.read()

    if evento in (psg.WIN_CLOSED, "Sair"):
        break

    # Limpa histórico
    if evento == "Limpar Histórico":
        janela["historico"].update("")
        continue

    # Consulta
    if evento == "Consultar":
        entrada = valores["input_moedas"].upper().replace(" ", "")
        
        if entrada == "":
            janela["resultado"].update("Digite pelo menos um código de moeda!\n", text_color="red")
            continue

        moedas = entrada.split(",")

        texto_resultado = ""
        texto_historico = janela["historico"].get()

        for cod in moedas:
            cotacao = pegar_cotacao(cod)

            nome_moeda = nomes_moedas.get(cod, "Moeda desconhecida")

            if cotacao is None:
                texto_resultado += f"[ERRO] Código inválido ou não encontrado: {cod}\n"
            else:
                texto_resultado += f"{cod} - {nome_moeda}: R$ {cotacao}\n"
                texto_historico += f"{cod}: R$ {cotacao}\n"

        janela["resultado"].update(texto_resultado, text_color="black")
        janela["historico"].update(texto_historico)

janela.close()
