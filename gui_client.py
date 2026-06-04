import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime
import logging
import os

from config import (
    HOST,
    PORT,
    BUFFER_SIZE,
    CLIENT_LOG,
    EXPORT_DIR
)

from encryption import (
    encrypt_message,
    decrypt_message
)

from theme import *

os.makedirs("logs", exist_ok=True)
os.makedirs(EXPORT_DIR, exist_ok=True)

logging.basicConfig(
    filename=CLIENT_LOG,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


class ChatClient:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Cryptographic Chat Application"
        )

        self.root.geometry("800x600")
        self.root.configure(bg=BG_COLOR)

        self.client = None
        self.connected = False
        self.username = ""

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.on_close
        )

        self.build_login_screen()

    def build_login_screen(self):

        self.login_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        self.login_frame.pack(expand=True)

        title = tk.Label(
            self.login_frame,
            text="Secure Chat Login",
            font=TITLE_FONT,
            bg=BG_COLOR,
            fg=TEXT_COLOR
        )

        title.pack(pady=20)

        self.username_entry = tk.Entry(
            self.login_frame,
            width=30,
            font=FONT
        )

        self.username_entry.pack(pady=10)

        login_button = tk.Button(
            self.login_frame,
            text="Login",
            command=self.login,
            bg=BUTTON_BG,
            fg=BUTTON_FG
        )

        login_button.pack(pady=10)

    def login(self):

        self.username = (
            self.username_entry
            .get()
            .strip()
        )

        if not self.username:
            return

        try:

            self.client = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            self.client.connect(
                (HOST, PORT)
            )

            self.client.send(
                encrypt_message(
                    self.username
                )
            )

            self.connected = True

            logging.info(
                f"{self.username} logged in"
            )

            self.login_frame.destroy()

            self.build_chat_screen()

            threading.Thread(
                target=self.receive_messages,
                daemon=True
            ).start()

        except Exception as e:

            messagebox.showerror(
                "Connection Error",
                str(e)
            )

    def build_chat_screen(self):

        top_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        top_frame.pack(
            fill=tk.X,
            padx=10,
            pady=5
        )

        self.status_label = tk.Label(
            top_frame,
            text="🟢 Connected",
            fg="lime",
            bg=BG_COLOR,
            font=FONT
        )

        self.status_label.pack(
            side=tk.LEFT
        )

        export_button = tk.Button(
            top_frame,
            text="Export Chat",
            command=self.export_chat,
            bg=BUTTON_BG,
            fg=BUTTON_FG
        )

        export_button.pack(
            side=tk.RIGHT,
            padx=5
        )

        logout_button = tk.Button(
            top_frame,
            text="Logout",
            command=self.logout,
            bg="#ff4444",
            fg="white"
        )

        logout_button.pack(
            side=tk.RIGHT,
            padx=5
        )

        self.chat_area = (
            scrolledtext.ScrolledText(
                self.root,
                bg=CHAT_BG,
                fg=TEXT_COLOR,
                font=FONT,
                state="disabled"
            )
        )

        self.chat_area.pack(
            fill=tk.BOTH,
            expand=True,
            padx=10,
            pady=10
        )

        bottom_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        bottom_frame.pack(
            fill=tk.X
        )

        self.message_entry = tk.Entry(
            bottom_frame,
            bg=ENTRY_BG,
            fg="white",
            font=FONT
        )

        self.message_entry.pack(
            side=tk.LEFT,
            fill=tk.X,
            expand=True,
            padx=10,
            pady=10
        )

        self.message_entry.bind(
            "<Return>",
            lambda event:
            self.send_message()
        )

        send_button = tk.Button(
            bottom_frame,
            text="Send",
            command=self.send_message,
            bg=BUTTON_BG,
            fg=BUTTON_FG
        )

        send_button.pack(
            side=tk.RIGHT,
            padx=10
        )

    def send_message(self):

        if not self.connected:
            return

        message = (
            self.message_entry
            .get()
            .strip()
        )

        if not message:
            return

        full_message = (
            f"{self.username}: {message}"
        )

        try:

            self.client.send(
                encrypt_message(
                    full_message
                )
            )

            logging.info(
                f"SENT: {full_message}"
            )

            self.message_entry.delete(
                0,
                tk.END
            )

        except:
            self.set_disconnected()

    def receive_messages(self):

        while self.connected:

            try:

                encrypted_message = (
                    self.client.recv(
                        BUFFER_SIZE
                    )
                )

                if not encrypted_message:
                    break

                message = decrypt_message(
                    encrypted_message
                )

                logging.info(
                    f"RECEIVED: {message}"
                )

                self.chat_area.config(
                    state="normal"
                )

                self.chat_area.insert(
                    tk.END,
                    message + "\n"
                )

                self.chat_area.config(
                    state="disabled"
                )

                self.chat_area.see(
                    tk.END
                )

            except:
                break

        self.set_disconnected()

    def export_chat(self):

        content = self.chat_area.get(
            "1.0",
            tk.END
        )

        filename = (
            datetime.now()
            .strftime(
                "chat_%Y%m%d_%H%M%S.txt"
            )
        )

        filepath = os.path.join(
            EXPORT_DIR,
            filename
        )

        with open(
            filepath,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(content)

        messagebox.showinfo(
            "Export Complete",
            f"Saved to\n{filepath}"
        )

    def logout(self):

        try:

            if self.connected:

                self.client.send(
                    encrypt_message(
                        "__LOGOUT__"
                    )
                )

        except:
            pass

        self.set_disconnected()

        self.root.destroy()

    def set_disconnected(self):

        self.connected = False

        try:
            self.client.close()
        except:
            pass

        if hasattr(
            self,
            "status_label"
        ):
            self.status_label.config(
                text="🔴 Disconnected",
                fg="red"
            )

    def on_close(self):

        self.logout()


root = tk.Tk()

app = ChatClient(root)

root.mainloop()