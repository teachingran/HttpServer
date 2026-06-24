import socket
from commands import *

BAD_REQUEST = "400 BAD REQUEST"
RESPONSE_OK  = "HTTP/1.1 200 OK\r\n"
LANDING_PAGE = "index.html"

class MyHttpServer:
    def __init__(self):
        self.server_socket = socket.socket()
        self.server_socket.bind(("", 8080))
        

    def parse_request(self, request_data):
#        print(f"parse_request.request_data: {request_data}")
        try:
            first_line = request_data.split('\n')[0]
#        print(f"parse_request.first_line: {first_line}")
            param = first_line.split()
            print(f"===== (1) parse_param.param : {param}")
            if len(param) >= 2:
                print(f"===== (2) parse_param.param : {param}")
                param = param[1][1::]
                print(f"===== (2) parse_param.param : {param}")
                if not param:
                    param = INDEX
                    print(f"===== (2.1) parse_param.param : {param}")
                cmd_name = param.split('/')[0]
                print(f"===== (2) parse_param.cmd_name : {cmd_name}")
                    
            return RESPONSE_OK, cmd_name, param
        except:
            return BAD_REQUEST, None, None
        

    def handle_client(self, client_soc):
        request_data = client_soc.recv(1024).decode('utf-8')
#        print(f'(1) request_data: {request_data}')
        
        if not request_data:
            print(f'(1.5) not request_data...')
            client_soc.close()
            return
#        print("2")
        status, cmd_name, param = self.parse_request(request_data)
        print(f'(2) param: {param}')
        print(f'(2) status: {status}')
        response = b"temp"
        try:
            cmd = CommandsMngr.get_command(cmd_name)
            print(f"cmd returned: {cmd}")
            response = cmd.on_command(param)
            print("====================================")
#            print(f"(3) response: {response}")
            print("====================================")
        except Exception as e:
            print(f"Error Type: {type(e).__name__}") 
            print(f"Error Message: {e}") 
            print(f"(3) cmd {cmd} failed with param {param}")
            print("====================================")
        
#        print(f'(3) response: {response}')
        client_soc.sendall(response)
        print("(4)")
       

    def run(self):
        self.server_socket.listen()
        print("MyHttpServer is listening...")
        while True:
            try:    
                client_soc, addr = self.server_socket.accept()
                self.handle_client(client_soc)
                print("========================================") 
                print("============= after self.handle_client()")
                print("========================================") 
            except:
                print("exception thrown")
            finally:
                client_soc.close()
            
    
def main():
    server = MyHttpServer()
    server.run()
    
if __name__ == "__main__":
   main()
