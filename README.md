## Intern Details

* Name: PRADEEP KUMAR R
* Intern ID:CITS2398


# Cryptographic Chat Application

## Overview

The Cryptographic Chat Application is a secure real-time messaging system developed using Python. The application uses a client-server architecture and Fernet symmetric encryption to ensure secure communication between connected users.

The project was developed as a Cybersecurity Internship Project for demonstrating secure communication, encryption, networking, logging, and multi-client handling.

---

## Objectives

* Build a secure chat application.
* Implement encrypted communication using cryptography.
* Demonstrate client-server networking concepts.
* Support multiple users simultaneously.
* Maintain logs and chat history.
* Export chat records for auditing purposes.

---

## Features

### Security Features

* Fernet Encryption
* Secure Key Generation
* Encrypted Message Transmission

### Communication Features

* Real-Time Messaging
* Multi-Client Support
* Username-Based Login
* Timestamps on Messages
* Join Notifications
* Leave Notifications

### User Interface

* Tkinter GUI
* Dark Theme Interface
* Connection Status Indicator
* Logout Functionality

### Logging and Auditing

* Server Logs
* Client Logs
* Chat History Storage
* Export Chat Logs

---

## Technologies Used

* Python 3
* Socket Programming
* Threading
* Tkinter
* Cryptography (Fernet)
* Logging Module

---

## Project Structure

```text
Crypto-Chat-App/
│
├── server.py
├── gui_client.py
├── encryption.py
├── config.py
├── theme.py
├── generate_key.py
├── requirements.txt
├── README.md
│
├── logs/
├── chat_history/
├── exports/
├── screenshots/
└── assets/
```

---

## Architecture

Client → Encryption → Socket Communication → Server

Server → Broadcast → Encryption → Connected Clients

All messages are encrypted using Fernet before transmission.

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd Crypto-Chat-App
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Generate Encryption Key

```bash
python generate_key.py
```

---

## Running the Application

### Start Server

```bash
python server.py
```

### Start Client

```bash
python gui_client.py
```

Open multiple client windows to test multi-user communication.

---

## Screenshots

### Login Screen

Insert login screenshot here.

### Chat Window

Insert chat window screenshot here.

### Export Feature

Insert export feature screenshot here.

### Logs

Insert logs screenshot here.

---

## Results

The application successfully provides secure encrypted communication between multiple clients while maintaining logs, chat history, and export functionality.

---

## Future Enhancements

* User Authentication
* Database Integration
* End-to-End Encryption Enhancements
* File Sharing Support
* Private Messaging
* Group Chats

---

## Conclusion

The Cryptographic Chat Application demonstrates practical implementation of secure communication using Python networking and cryptography concepts. The project successfully integrates encryption, multi-client communication, GUI development, and logging mechanisms in a single cybersecurity-focused application.
