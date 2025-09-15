""" This will be the backend handler for the web application"""
import socket
import json
import threading
import logging
from datetime import datetime

PORT=8000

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
        logging.info(f"Server initialized on {self.host}:{self.port}")


    def setup_logging(self):
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', handlers=[logging.FileHandler("logs/server_log.txt"), logging.StreamHandler()])
    
    def start(self):
        self.active = True
        self.socket.listen(3)
        logging.info(f"Listening on {self.host}:{self.port} . . . ")
        print("Waiting on incoming connections . . .")
        try:
            while self.active: #Looping over incoming connections
                command = input(">> ")
                if command in ['exit', 'quit', 'shutdown']:
                    self.active = False
                    self.socket.close()
                    logging.info("Server shutting down . . .")
                    return 
                client, addr = self.socket.accept()
                logging.info(f"Incoming connection at {addr} . . .")
                fork_client = threading.Thread(target=self.handle_client, args=(client, addr)) #creating a thread to handle the incoming connection
                fork_client.start()
        except Exception as e:
            logging.info(f"Network Error: Connection not established: {e}")
        except KeyboardInterrupt:
            logging.info("Server is shutting down.")

    def handle_client(self, client, addr):
        """ Function to handle individual connection"""
        try:
            socket_file = client.makefile('r', encoding='utf-8', newline="\r\n")
            #reading request line from request
            request_line = socket_file.readline()
            if not request_line: return

            method, path, version = request_line.split()
            
            #reading headers
            headers = {}
            while True:
                h_line = socket_file.readline()
                if h_line == "\r\n": break
                header, value = h_line.split(":", 1)
                headers[header.strip()] = value.strip()
            
            self.log_request(method, path, headers, version)

            body=""
            if 'Content-Length' in headers:
                content_length = int(headers['Content-Length'])
                #reading the body based on the 
                body = socket_file.read(content_length)
            
            response_body_json = {}
            status_code = 200

            #Handling the CORS preflight request
            if method == 'OPTIONS':
                response_body_json = {}
                status_code = 204 #No content
            
            #Request Handling 
            if method == 'GET':
                match(path):
                    case "/healthy-check":
                        response_body_json = {'status': "Healthy"}
                        status_code = 200
                    case "/get-data":
                        response_body_json = {'Data':'Hello World'}
                    case _:
                        response_body_json = {'Error': "Not Found"}
                        status_code = 404

            elif method == 'POST':
                match(path):
                    case _:
                        response_body_json = {'Error': "Not Found"}
                        status_code = 404

            elif method == 'PUT':
                match(path):
                    case _:
                        response_body_json = {'Error': "Not Found"}
                        status_code = 404

            elif method == 'DELETE':
                match(path):
                    case _:
                        response_body_json = {'Error': "Not Found"}
                        status_code = 404
            
            else:
                response_body_json = {'Error': "Method not allowed"}
                status_code = 405

            
            response_body = json.dumps(response_body_json)
            
            #Constructing HTTP response and headers
            response_headers = ""
            response_headers += f"HTTP/1.1 {status_code}\r\n"
            response_headers += "Content-Type: application/json\r\n"
            response_headers += f"Content-Length: {len(response_body)}\r\n"
            response_headers += "Access-Control-Allow-Origin: *\r\n"
            response_headers += "Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS\r\n"
            response_headers += "Access-Control-Allow-Headers: Content-Type\r\n"
            response_headers += "\r\n"

            full_response = (response_headers + response_body).encode() #encoding in utf-8 by default
            client.sendall(full_response)

        except (socket.error, ConnectionResetError) as e:
            logging.error(f"Client connection error: {e}")

        finally:
            client.close()
            logging.info("Connection closed.")

    def log_request(self, method, path, headers, version):
        #Logging the incoming request from
        request_log = (
        "---- Received Request-----"
        f"Method: {method}\n"
        f"Path: {path}\n"
        f"Version: {version}\n"
        f"Request Headers: {headers}\n"
        "---------------------------\n"
        )
        logging.info(request_log)
            

if __name__ == '__main__':
    server = HttpServer()
    server.start()
