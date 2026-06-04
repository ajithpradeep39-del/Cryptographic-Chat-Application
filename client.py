import socket
import threading
import logging
from datetime import datetime

from config import (
    HOST,
    PORT,
    BUFFER_SIZE,
    CLIENT_LOG
)

from encryption import (
    encrypt_message,
    decrypt_message
)

logging.basicConfig(
    filename=CLIENT_LOG,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


class ChatClient:

    def __init__(self):

        self.username = input(
            "Enter Username: "
        )

        self.client = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        self.client.connect(
            (HOST, PORT)
        )

        self.client.send(
            self.username.encode()
        )

        print(
            "\nConnected Successfully!"
        )

    def receive_messages(self):

        while True:

            try:

                encrypted_message = (
                    self.client.recv(
                        BUFFER_SIZE
                    )
                )

                plaintext = (
                    decrypt_message(
                        encrypted_message
                    )
                )

                print(
                    "\n" + plaintext
                )

            except Exception:

                print(
                    "\nConnection Lost."
                )

                self.client.close()

                break

    def send_messages(self):

        while True:

            message = input()

            timestamp = (
                datetime.now()
                .strftime("%H:%M:%S")
            )

            formatted_message = (
                f"[{timestamp}] "
                f"{self.username}: "
                f"{message}"
            )

            encrypted_message = (
                encrypt_message(
                    formatted_message
                )
            )

            try:

                self.client.send(
                    encrypted_message
                )

                logging.info(
                    formatted_message
                )

            except Exception:

                print(
                    "Failed to send message."
                )

                break

    def start(self):

        receive_thread = threading.Thread(
            target=self.receive_messages
        )

        receive_thread.daemon = True

        receive_thread.start()

        self.send_messages()


if __name__ == "__main__":

    chat_client = ChatClient()

    chat_client.start()