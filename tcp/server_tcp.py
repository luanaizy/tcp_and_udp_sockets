import socket
import threading
import random

HOST = '0.0.0.0'
PORTA = 8888

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind((HOST, PORTA))
servidor.listen()

print(f"[SERVER] Servidor iniciado [TCP]")

while True:
    try:
        cliente, endereco = servidor.accept()
        print(f"[INFO] Cliente conectado: {endereco}")
        cliente.send("\n[SERVIDOR] Bem-vindo! Envie no formato valor/moeda (ex: 10/dolar)".encode('utf-8'))

        while True:
            dados = cliente.recv(1024)
            if not dados:
                print(f"[INFO] Cliente desconectado: {endereco}")
                break

            msg = dados.decode('utf-8').strip()
            print(f"[CLIENTE {endereco}]: {msg}")

            if '/' in msg:
                try:
                    valor_str, moeda = msg.split('/')
                    valor = float(valor_str.replace(',', '.').strip())
                    moeda = moeda.strip().lower()
                    cotacao = random.uniform(5.0, 7.0)
                    convertido = valor / cotacao
                    resposta = (f"[SERVIDOR] Cotação simulada: 1 {moeda.upper()} = R$ {cotacao:.2f}\n"
                                f"R$ {valor:.2f} equivalem a {convertido:.2f} {moeda.upper()}.")
                except Exception as e:
                    resposta = f"[ERRO] Formato inválido ou erro ao converter: {e}"
            else:
                resposta = "[SERVIDOR] Use o formato valor/moeda (ex: 10/dolar)"

            cliente.send(resposta.encode('utf-8'))

        cliente.close()

    except Exception as e:
        print(f"[ERRO] {e}")
        break

servidor.close()
