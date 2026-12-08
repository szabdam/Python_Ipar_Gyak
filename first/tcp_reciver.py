
import signal
import msvcrt
import socket

running = True

def shutdown_handler(signum, frame):
    print("Szerver leállítása szignállal...")
    global running
    running = False

def main():
    signal.signal(signal.SIGINT, shutdown_handler)
    signal.signal(signal.SIGTERM, shutdown_handler)

    host = "127.0.0.1"
    port = 5000

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    conn = None

    global running

    try:
        sock.bind((host, port))
        sock.listen(5)
        sock.settimeout(0.5)
        print("Szerver várakozik a kliensre...")

        while running:
            try:
                conn, addr = sock.accept()
                break
            except socket.timeout:
                continue

        if conn is None:
            print("Nem érkezett kliens, a szerver leáll.")
            return

        conn.settimeout(0.5)

        conn.sendall("Csatlakozva szerverre".encode())
        print("Csatlakoztatott kliens:", addr)

        while running:
            if msvcrt.kbhit():
                key = msvcrt.getch().decode("utf-8").lower()

                if key == 'q':
                    running = False

            try:
                # Adatok fogadása
                data = conn.recv(1024)

                # Kliens lekapcsolódásának ellenőrzése
                if not data:
                    print("A kliens lekapcsolódott.")
                    running = False
                    break

                print(data.decode())

            except socket.timeout:
                # Nem érkezett adat, újraindul a ciklus
                continue

    except socket.error as error:
        print("Socket hiba:", error)

    finally:
        # Klienskapcsolat lezárása
        if conn is not None:
            conn.close()
            print("Klienskapcsolat lezárva.")

        # Szerver socket lezárása
        sock.close()
        print("Szerver leállítva.")


if __name__ == "__main__":
    main()
