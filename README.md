# 🔄 FileTransfer

A simple, lightweight and open-source application for transferring files and messages between computers over a local network.

FileTransfer uses TCP sockets and provides a simple terminal-based interface.

> 🚧 This project is under development.

---

## ✨ Features

* 📁 Send files
* 📥 Receive files
* 💬 Send messages
* 🌐 Local network (LAN) transfer
* 🔌 TCP-based communication
* 🖥️ Terminal-based interface
* 🐧 Linux support
* 🪟 Windows support
* 🔓 Open source

---

## 📥 Download

You **do not need to install Python** to use FileTransfer.

Download the executable for your operating system:

### 🪟 Windows

Download:

```text
FileTransfer.exe
```

Then simply run it.

### 🐧 Linux

Download:

```text
FileTransfer
```

Make it executable if necessary:

```bash
chmod +x FileTransfer
```

Then run:

```bash
./FileTransfer
```

---

## 🚀 How to Use

Run FileTransfer on both computers.

### Receiving a file

On the computer that should receive the file, select:

```text
Receive On This PC
```

The application will wait for an incoming connection.

Give your IP address to the sender.

Example:

```text
192.168.1.20
```

### Sending a file

On the sending computer, select:

```text
Send From This PC
```

Then choose:

```text
File
```

Enter the receiver's IP address:

```text
192.168.1.20
```

Then enter the path of the file you want to send.

---

## 💬 Sending Messages

You can also send text messages between computers.

Select:

```text
Send From This PC
        ↓
     Message
```

Enter the receiver's IP address and then type your message.

---

## 🌐 Network

FileTransfer is designed primarily for use over a local network (LAN).

Example:

```text
Computer A                    Computer B

192.168.1.10  ──────────────>  192.168.1.20
              TCP : 5000
```

Both computers must be able to communicate with each other over the network.

The default port is:

```text
5000
```

If your firewall asks for permission, allow FileTransfer to communicate over your local network.

---

## 🔐 Security

FileTransfer currently uses a direct TCP connection without encryption or authentication.

Do not use it to transfer sensitive information over an untrusted network.

Only accept connections from devices you trust.

---

## 👨‍💻 For Developers

If you want to modify or build the project from source, clone the repository:

```bash
git clone https://github.com/Msp-92/FileMessageTransfer.git
```

### Linux

first clone the repository
```bash
git clone https://github.com/Msp-92/FileMessageTransfer.git
```


Just Run
```bash
FileTransfer
```

### Windows


first clone the repository
```bash
git clone https://github.com/Msp-92/FileMessageTransfer.git
```


Just Run
```text
FileTransfer.exe
```

---

## 🛠️ Technologies

* Python
* Socket / TCP
* Curses

---

## 🗺️ Roadmap

* [ ] Automatic device discovery
* [ ] Multiple simultaneous transfers
* [ ] Better error handling
* [ ] Authentication
* [ ] Encrypted communication
* [ ] Improved UI

---

## 🤝 Contributing

Contributions are welcome!

You can fork the project, make your changes, and open a Pull Request.

Bug reports and feature suggestions are also welcome.


---

## ⭐ Support

If you find FileTransfer useful, consider giving the repository a ⭐.

Made with 💚 and Python By MSP.
