# 💬 Python TCP Chat Application

A simple multiplayer chat application built with **Python**, featuring a graphical user interface and real-time message exchange between connected clients.

## 🚀 Features

- **Real-time messaging** – Send and receive messages between connected users.
- **Multiple clients** – The server supports multiple simultaneous connections.
- **Graphical User Interface** – Built with CustomTkinter.
- **Username customization** – Change your display name through the side menu.
- **Automatic message broadcasting** – Messages are forwarded to all other connected clients.
- **Multithreading** – Allows the server to handle multiple clients simultaneously.

## 🛠️ Technologies Used

- Python 3
- Socket Programming (TCP)
- Threading
- CustomTkinter
- Pillow (PIL)

## 📁 Project Structure

```text
Python-TCP-Chat/
│
├── server.py       # TCP server
├── chat.py         # Chat client and GUI
└── README.md       # Project documentation
```

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

2. Navigate to the project directory:

```bash
cd YOUR-REPOSITORY
```

3. Install the required libraries:

```bash
pip install customtkinter pillow
```

## ▶️ How to Run

**1. Start the server**

```bash
python server.py
```

**2. Start the client**

Open another terminal and run:

```bash
python chat.py
```

You can launch multiple clients to communicate with each other.

## ⚙️ How It Works

The project consists of two main components:

**Server (`server.py`)**
- Creates a TCP socket.
- Listens for incoming client connections on port `8080`.
- Handles each client in a separate thread.
- Broadcasts received messages to other connected clients.

**Client (`chat.py`)**
- Provides a graphical chat interface.
- Connects to the server using TCP.
- Sends and receives messages.
- Allows users to change their usernames.
- Uses a separate thread to receive incoming messages.

## 🔮 Future Improvements

- Private messaging between users.
- Online user list.
- Improved graphical interface.
- Message history.
- Better connection and error handling.
- User authentication.

## 👨‍💻 Author

Created as a Python programming project.

---

⭐ If you like this project, consider giving it a star!
