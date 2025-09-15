""" This will be the backend handler for the web application"""
import socket
import json
import threading
import logging
from datetime import datetime

PORT=8000

#message format design
MESSAGE_TYPES = {
    'CONNECT': 'connect',
    'TEST_RUN': 'test_run',
    'TEST_STATUS': 'test_status',
    'RESULT': 'result',
    'ERROR': 'error'
}

def create_message(msg_type, data, client_id=None):
    return json.dumps({
        'type': msg_type,
        'timestamp': datetime.now().isoformat(),
        'client_id': client_id,
        'data': data
    })

#Creating a server class that will handle the server interactions 
class HttpServer:
    def __init__(self, host="127.0.0.1", port=PORT):
        self.host = host
        self.port = port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.socket.bind((self.host, self.port))
        self.active = False
        self.clients = {}
        self.setup_logging()

    
    def start(self):
        self.active = True
        self.socket.listen(3)
        print(f"Listening on {self.host}:{self.port} . . . ")
        print("Waiting on incoming connections . . .")
        while self.active: #Looping over incoming connections
            try:
                client, addr = self.socket.accept()
                print(f"Incoming connection at {addr} . . .")
                fork_client = threading.Thread(target=self.handle_client, args=(client, addr)) #creating a thread to handle the incoming connection
                fork_client.start()
            except Exception as e:
                self.log_error(f"Network Error: Connection not established: {e}")

    def handle_client(self, client, addr):
        #Hanlding client connection
        client_id = self.generate_client_id()
        self.clients[client_id] = client
        try:
            while True:
                data = client.recv(1024).decode('utf-8')
                if not data :break

                message = self.parse_message(data)
                response = self.process_message(message, client_id)

                if response:
                    client.send(response.encode('utf-8'))

        except Exception as e:
            self.log_error(f"Client {client_id} error: {e}")
        finally:
            self.disconnect_client(client_id)
        
    def broadcast_message(self, message, exclude_client=None):
        #Broadcasting message to all clients
        disconnected_clients = []

        for clientid, client in self.clients.items():
            if clientid == exclude_client:
                continue
                
            try:
                client.send(message.encode('utf-8'))
            except:
                disconnected_clients.append(clientid)

        #Cleaning up disconnected clients
        for client_id in disconnected_clients:
            self.disconnect_client(client_id)

    #Setting up a logger for info error and debugging
    
        