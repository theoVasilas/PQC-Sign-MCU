"""Στέλνει ένα μήνυμα UDP στη NUCLEO-H753ZI με την Python 3."""

import socket
import sys

PC_IP = "192.168.10.1"
BOARD_IP = "192.168.10.200"
BOARD_PORT = 5005


def main():
    if len(sys.argv) > 2:
        print('Χρήση: python send_udp.py ["μήνυμα ASCII"]', file=sys.stderr)
        return 2

    message = sys.argv[1] if len(sys.argv) == 2 else "Hello STM32"
    if not 1 <= len(message) <= 128 or not all(" " <= c <= "~" for c in message):
        print("Χρειάζονται 1 έως 128 εκτυπώσιμοι χαρακτήρες ASCII.", file=sys.stderr)
        return 2

    payload = message.encode("ascii")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            # Η θύρα 0 αφήνει το λειτουργικό να επιλέξει ελεύθερη θύρα.
            sock.bind((PC_IP, 0))
            sent = sock.sendto(payload, (BOARD_IP, BOARD_PORT))
    except OSError as error:
        print(f"Σφάλμα UDP από {PC_IP} προς {BOARD_IP}:{BOARD_PORT}. {error}",
              file=sys.stderr)
        return 1

    if sent != len(payload):
        print(f"Ατελής αποστολή UDP ({sent} από {len(payload)} bytes).", file=sys.stderr)
        return 1

    print(f"Ο υπολογιστής έστειλε {sent} bytes προς {BOARD_IP}:{BOARD_PORT}.")
    print("Για επιβεβαίωση παραλαβής, αναζήτησε στο Serial Monitor (115200 baud)")
    print(f"UDP RX ({sent} bytes) {message}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
