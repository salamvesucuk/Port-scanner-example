import socket
import threading
import time

print("Port scanner example")

target_url = "scanme.nmap.org"
try:
    target_ip = socket.gethostbyname(target_url)
except socket.gaierror:
    print("Connection error")
    
the_lock = threading.Lock()

start_time = time.Time()

def port_scanner():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.0)
        answer = s.connect_ex((target_ip, port))
        if answer == 0:
            while the_lock:
                print(f"Port {port} is open")


open_ports = []
worker = threading.Thread(target= port_scanner, args(port,))
worker.start()
if answer == 0:
    open_ports.append(worker)
for worker in open_ports:
    worker.join()
    
