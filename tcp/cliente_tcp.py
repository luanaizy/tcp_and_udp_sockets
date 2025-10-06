import socket
import threading

terminado = False

def receber_mensagens(servidor_socket):
    global terminado
    while not terminado:
        try:
            mensagem_bytes = servidor_socket.recv(1024)
            print(f"\r{mensagem_bytes.decode('utf-8')}\n", end="") 
        except Exception as e:
            if not terminado:
                print(f"\n[ERRO] Ao receber mensagem: {e}")
            terminado = True
            break
    print("Thread de recebimento finalizada.")


servidor_ip =input("Digite o IP do servidor (ex: 127.0.0.1): ")
servidor_porta = 8888 					

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #usando ipv4 e tcp
cliente.settimeout(10.0)
try:
    cliente.connect((servidor_ip, servidor_porta))
except Exception as e:
    print("connect falhou:", e)

print(f"[*] Conectado ao servidor em {servidor_ip}:{servidor_porta}")

thread_recebimento = threading.Thread(target=receber_mensagens, args=(cliente,))
thread_recebimento.daemon = True
thread_recebimento.start()

print("\n--- Bem-vindo ao Chat! ---")
print("Digite 'sair' para encerrar.")

#loop para envio de mensagens
while not terminado:
    try:
        mensagem_enviar = input("Você: ")
        if mensagem_enviar.lower() == 'sair':
            terminado = True
            break

        cliente.send(mensagem_enviar.encode('utf-8'))

    except (EOFError, KeyboardInterrupt):
        print("\n[INFO] Saindo do chat...")
        terminado = True
        break
    except Exception as e:
        print(f"[ERRO] Ao enviar mensagem: {e}")
        terminado = True
        break

cliente.close()
print("[CLIENTE] Encerrado.")