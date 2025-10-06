import socket
import random

HOST = '0.0.0.0'
PORTA = 8888

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind((HOST, PORTA))

print(f"[SERVER] Servidor iniciado [UDP]")

while True:
    try:
        mensagem_bytes, endereco_cliente = servidor.recvfrom(1024)
        mensagem_string = mensagem_bytes.decode('utf-8').strip()
        print(f"[CLIENTE {endereco_cliente}]: {mensagem_string}")

        if '/' in mensagem_string:
            try:
                valor_str, moeda = mensagem_string.split('/')
                valor_reais = float(valor_str.replace(',', '.').strip())
                moeda = moeda.strip().lower()
                cotacao = random.uniform(5.0, 7.0)
                valor_convertido = valor_reais / cotacao

                resposta = (f"[SERVIDOR] Cotação simulada: 1 {moeda.upper()} = R$ {cotacao:.2f}\n"
                            f"R$ {valor_reais:.2f} equivalem a {valor_convertido:.2f} {moeda.upper()}.")
            except Exception as e:
                resposta = f"[ERRO] Formato inválido ou erro ao converter: {e}"
        else:
            resposta = "[SERVIDOR] Use o formato valor/moeda (ex: 10/dolar)"

        servidor.sendto(resposta.encode('utf-8'), endereco_cliente)

    except Exception as e:
        print(f"[ERRO] {e}")
        break

servidor.close()
