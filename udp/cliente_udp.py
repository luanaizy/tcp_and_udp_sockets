import socket
import threading

terminado = False

def receber_mensagens(cliente_socket):
    global terminado
    while not terminado:
        try:
            mensagem_bytes, _ = cliente_socket.recvfrom(1024) 
            print(f"\r{mensagem_bytes.decode('utf-8')}\n", end="") 
        except Exception as e:
            if not terminado:
                print(f"\n[ERRO] Ao receber mensagem: {e}")
            terminado = True
            break
    print("Thread de recebimento finalizada.")


servidor_ip =input("Digite o IP do servidor (ex: 127.0.0.1): ")
servidor_porta = 8888

cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
cliente.bind(('', 0))
cliente.settimeout(10.0)
print(f"[*] Conectado ao servidor em {servidor_ip}:{servidor_porta}")

thread_recebimento = threading.Thread(target=receber_mensagens, args=(cliente,))
thread_recebimento.daemon = True
thread_recebimento.start()

print("\n--- Bem-vindo ao Chat! ---")
print("Digite 'sair' para encerrar.")

#loop para envio de mensagens
while not terminado:
    try:
        mensagem_enviar = input("Você: ").strip()
        if mensagem_enviar.lower() == 'sair':
            terminado = True
            break

        cliente.sendto(mensagem_enviar.encode('utf-8'), (servidor_ip, servidor_porta))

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
