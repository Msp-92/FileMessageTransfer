import socket
import curses
import os
import struct

def send_file(client,file_path):
    filename = os.path.basename(file_path)
    filename_bytes = filename.encode("utf-8")
    filesize = os.path.getsize(file_path)
    client.sendall(
        struct.pack("!I", len(filename_bytes))
    )
    client.sendall(
        filename_bytes
    )
    client.sendall(
        struct.pack("!Q", filesize)
    )
    with open(file_path,'rb') as f:
        while True:
            data = f.read(64 * 1024)
            if not data:
                break
            client.sendall(data)



def get_local_ip():

    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except:
        return "127.0.0.1"
    finally:
        s.close()

    return ip

def recv_exact(client, size):

    data = b""

    while len(data) < size:

        chunk = client.recv(
            size - len(data)
        )

        if not chunk:
            raise ConnectionError(
                "Connection closed"
            )

        data += chunk

    return data

def receive_file(client,path):

    name_length = struct.unpack(
        "!I",
        recv_exact(client, 4)
    )[0]

    filename = recv_exact(
        client,
        name_length
    ).decode("utf-8")


    filesize = struct.unpack(
        "!Q",
        recv_exact(client, 8)
    )[0]
    if not path.endswith('/'):
        path += '/'
    with open(path + filename, "wb") as file:

        received = 0

        while received < filesize:

            data = client.recv(
                min(64 * 1024, filesize - received)
            )

            if not data:
                raise ConnectionError(
                    "Connection closed"
                )

            file.write(data)

            received += len(data)

    return filename

def get_input(stdscr, message):

    stdscr.clear()

    stdscr.addstr(2, 5, message)
    stdscr.refresh()

    curses.curs_set(1)
    curses.echo()

    value = stdscr.getstr(3, 5, 100).decode("utf-8")

    curses.curs_set(0)

    return value

def reciveOnThisPC(stdscr):

    stdscr.clear()

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.bind(("0.0.0.0", 5000))
    server.listen()
    ip = get_local_ip()
    stdscr.addstr(
                    1,
                    5,
                    f"Your Ip : {ip}"
                )
    stdscr.addstr(
                    2,
                    5,
                    "Enter This IP In the reciver"
                )
    stdscr.addstr(
                5,
                5,
                "Waiting for connect ...."
            )
    stdscr.refresh()
    client, address = server.accept()
    stdscr.clear()
    stdscr.refresh()

    stdscr.addstr(
        1,
        5,
        f"Connected to {address[0]}:{address[1]}"
    )
    stdscr.refresh()
    y = 3

    while True:
        data_type = recv_exact(client, 1)
        if data_type == b"F":
            path = get_input(stdscr,'Where Do You Want to recive this file?')
            filename = receive_file(client,path)
            stdscr.clear()
            stdscr.refresh()
            stdscr.addstr(1, 5, 'Process Sucsessfuly finished!!')
            stdscr.addstr(3, 5, 'Press Any key to coninue....')
            stdscr.refresh()
            key = stdscr.getch()
            if key:
                break

        elif data_type == b"M":

            data = client.recv(4096)

            message = data.decode("utf-8")
            if not data:
                client.close()
                server.close()
                break

            stdscr.addstr(y, 5, message)
            y += 1
            stdscr.refresh()
    client.close()
    server.close()
    
def sendFromThisPC(stdscr):

    selected = 0

    options = [
        "File",
        "Message"
    ]

    while True:

        stdscr.clear()

        stdscr.addstr(
            1,
            5,
            "Choose what do you want to send?"
        )

        for i, option in enumerate(options):

            if i == selected:

                stdscr.attron(
                    curses.color_pair(1)
                )

                stdscr.addstr(
                    3 + i,
                    5,
                    "> " + option
                )

                stdscr.attroff(
                    curses.color_pair(1)
                )

            else:

                stdscr.addstr(
                    3 + i,
                    5,
                    "  " + option
                )

        stdscr.addstr(
            8,
            5,
            "↑ ↓ Choose || Enter Select || Q Exit"
        )

        stdscr.refresh()

        key = stdscr.getch()

        if key == curses.KEY_UP:

            selected -= 1

            if selected < 0:
                selected = len(options) - 1

        elif key == curses.KEY_DOWN:

            selected += 1

            if selected >= len(options):
                selected = 0

        elif key in [10, 13, curses.KEY_ENTER]:

            ip = get_input(
                stdscr,
                "Enter receiver IP:"
            )

            client = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            try:

                client.connect(
                    (ip, 5000)
                )
                if selected == 0:
                    # File
                    file_path = get_input(
                        stdscr,
                        "Enter file path:"
                    )
                    if not os.path.isfile(file_path):

                        stdscr.clear()

                        stdscr.addstr(
                            2,
                            5,
                            "File not found!"
                        )

                        stdscr.refresh()
                        stdscr.getch()

                    else:
                        client.sendall(b"F")
                        send_file(
                            client,
                            file_path
                        )

                        stdscr.clear()

                        stdscr.addstr(
                            2,
                            5,
                            "File sent successfully!"
                        )
                        stdscr.addstr(
                                                    4,
                                                    5,
                                                    "Press Any Key to Continue..."
                                                )

                        stdscr.refresh()

                        key = stdscr.getch()
                        if key:
                            break



                else:
                    # Message
                    while True:
                        msg = get_input(stdscr,'Message (q for exit) : ')
                        if msg == 'q' or msg == 'Q':
                            break
                        client.sendall(b"M")
                        client.send(msg.encode())

            except ConnectionRefusedError:

                stdscr.clear()

                stdscr.addstr(
                    2,
                    5,
                    "Connection refused!"
                )

                stdscr.addstr(
                    4,
                    5,
                    "Press any key..."
                )

                stdscr.refresh()
                stdscr.getch()

            except socket.timeout:

                stdscr.clear()

                stdscr.addstr(
                    2,
                    5,
                    "Connection timeout!"
                )

                stdscr.refresh()
                stdscr.getch()

            finally:

                client.close()

        elif key in [ord("q"), ord("Q")]:

            break


def menu(stdscr):

    curses.curs_set(0)

    curses.start_color()
    curses.init_pair(
        1,
        curses.COLOR_BLACK,
        curses.COLOR_CYAN
    )

    selected = 0

    options = [
        "Recive On This PC",
        "Send From This PC"
    ]

    while True:

        stdscr.clear()

        stdscr.addstr(
            1,
            5,
            "Choose what do yo want?"
        )

        for i, option in enumerate(options):

            if i == selected:

                stdscr.attron(
                    curses.color_pair(1)
                )

                stdscr.addstr(
                    3 + i,
                    5,
                    "> " + option
                )

                stdscr.attroff(
                    curses.color_pair(1)
                )

            else:

                stdscr.addstr(
                    3 + i,
                    5,
                    "  " + option
                )

        stdscr.addstr(
            8,
            5,
            "↑ ↓ Chose || Enter Select || Q Exit"
        )

        stdscr.refresh()

        key = stdscr.getch()

        if key == curses.KEY_UP:

            selected -= 1

            if selected < 0:
                selected = len(options) - 1

        elif key == curses.KEY_DOWN:

            selected += 1

            if selected >= len(options):
                selected = 0
            

        elif key in [10, 13, curses.KEY_ENTER]:

            if selected == 0:
                reciveOnThisPC(stdscr)
            else:
                sendFromThisPC(stdscr)

        elif key in [ord("q"), ord("Q")]:

            break


curses.wrapper(menu)