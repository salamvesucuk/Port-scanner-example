import socket
import threading
import time

print("Port scanner example")

target_url = "scanme.nmap.org"
try:
    target_ip = socket.gethostbyname(target_url)
except socket.gaierror:
    print("Connection error")
    exit()
    
the_lock = threading.Lock()

start_time = time.time()

def port_scanner(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.0)
        answer = s.connect_ex((target_ip, port))
        if answer == 0:
            with the_lock:
                print(f"Port {port} is open")


open_ports = []

for port in range(1,101):
    worker = threading.Thread(target= port_scanner, args=(port,))
    open_ports.append(worker)
    worker.start()

for worker in open_ports:
    worker.join()

end_time = time.time()

the_time = round(end_time - start_time, 2)
print(f"Scan completed, in {the_time} seconds finished")
