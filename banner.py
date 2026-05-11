'''
Python Scripts to grab Banner for given ip_address and port_number
'''
import socket

target_ip = input("Target IP: ")
target_port = int(input("Target Port: "))

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

sock.settimeout(3)

recv = sock.connect_ex((target_ip, target_port))

if recv == 0:
    print(f" PORT {target_port} is OPEN")

    try:
         banner = sock.recv(1024).decode().strip()

         print(f"Banner : {banner}")

    except:

        print("No BANNER found")

else:

    print(f"{target_port} is CLOSED")

sock.close()
