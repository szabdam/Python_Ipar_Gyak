import socket

def main():
    host = "127.0.0.1"
    port = 5000

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind((host, port))
        sock.listen(5)

        connections = []
        conn, addr = sock.accept()
        connections.append(conn)
        conn.send("Csatlakozva szerverre".encode())
        print("Csatlakoztatott Kliens")

        # data_lst = []
        for conn in connections:
            data = conn[0].recv(1024).decode()

            if not data:
                continue
            print(data)
            # data_lst.append(data)
        
        if conn:
            conn.send("Kapcsolat lezárva a Szerverrel".encode())
            conn.close()
            print("Kapcsolat lezárva a Klienssel")
    except socket.error as message:
        print('Bind failed. Error Code : ' 
          + str(message[0]) + ' Message ' 
          + message[1])
    

if __name__ == "__main__":
    main()