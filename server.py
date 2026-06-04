import socket
import threading
import os
import logging
from datetime import datetime

from config import (
    HOST,
    PORT,
    BUFFER_SIZE,
    SERVER_LOG,
    CHAT_HISTORY_DIR
)
from encryption import encrypt_message, decrypt_message

os.makedirs("logs", exist_ok=True)
os.makedirs(CHAT_HISTORY_DIR, exist_ok=True)

logging.basicConfig(
    filename=SERVER_LOG,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

CHAT_HISTORY_FILE = os.path.join(
    CHAT_HISTORY_DIR,
    "chat_history.txt"
)

clients = {}
lock = threading.Lock()


def get_timestamp():
    return datetime.now().strftime("%H:%M:%S")


def save_chat(message):
    with open(
        CHAT_HISTORY_FILE,
        "a",
        encoding="utf-8"
    ) as file:
        file.write(message + "\n")


def broadcast(message):

    encrypted = encrypt_message(message)

    save_chat(message)

    with lock:
        for client in list(clients.keys()):
            try:
                client.send(encrypted)
            except:
                clients.pop(client, None)


def system_message(message):

    msg = (
        f"[{get_timestamp()}] "
        f"*** {message} ***"
    )

    logging.info(message)

    broadcast(msg)


def handle_client(client):

    username = None

    try:

        encrypted_username = client.recv(
            BUFFER_SIZE
        )

        username = decrypt_message(
            encrypted_username
        )

        with lock:
            clients[client] = username

        logging.info(
            f"{username} connected"
        )

        system_message(
            f"{username} joined the chat"
        )

        while True:

            encrypted_message = client.recv(
                BUFFER_SIZE
            )

            if not encrypted_message:
                break

            message = decrypt_message(
                encrypted_message
            )

            if message == "__LOGOUT__":
                break

            final_message = (
                f"[{get_timestamp()}] "
                f"{message}"
            )

            print(final_message)

            logging.info(final_message)

            broadcast(final_message)

    except Exception as e:

        logging.error(str(e))

    finally:

        with lock:
            if client in clients:
                username = clients.pop(client)

        if username:

            logging.info(
                f"{username} disconnected"
            )

            system_message(
                f"{username} left the chat"
            )

        try:
            client.close()
        except:
            pass


def start_server():

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server.bind((HOST, PORT))
    server.listen()

    print(
        f"[*] Server listening on "
        f"{HOST}:{PORT}"
    )

    logging.info(
        f"Server started on {HOST}:{PORT}"
    )

    while True:

        client, address = server.accept()

        logging.info(
            f"Connection from {address}"
        )

        thread = threading.Thread(
            target=handle_client,
            args=(client,),
            daemon=True
        )

        thread.start()


if __name__ == "__main__":
    start_server()