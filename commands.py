import os


INDEX = "index.html"
CALC = "calc"
ERROR = "error"
CSS = "css"
JS = "js"
IMGS = "imgs"

NOT_FOUND = "HTTP/1.1 404 NOT FOUND\r\nContent-Length: 0\r\n\r\n"

HTML_TEXT = 'text/html'
CSS_TEXT = 'text/css'
JS_TEXT = 'application/javascript'  
IMGS_TEXT = 'image/jpeg'

class Command:
    def on_command(self, context):
        pass
        
    def _read_binary(self, file_name):
        if not os.path.exists(file_name):
            print(f" file {file_name} does NOT exist")
            return False, NOT_FOUND.encode("utf-8")
        # 2. Read the HTML file content
        print(f" file {file_name} DOES exist")
        response_body = ""
        with open(file_name, "rb") as file:
            response_body = file.read()
        return True, response_body

    def _response(self, response_body, content_type):
        response_headers = (
            "HTTP/1.1 200 OK\r\n"
            f"Content-Type: {content_type}; charset=utf-8\r\n"  
            f"Content-Length: {len(response_body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode('utf-8')
        
        return response_headers + response_body
    

class IndexCmd(Command):
    def on_command(self, context):
        print("======= IndexCmd.on_command")
        res, response_body = self._read_binary(INDEX)
        if not res:
            return NOT_FOUND.encode("utf-8")

        return self._response(response_body, HTML_TEXT)

class CssCmd(Command):
    def on_command(self, context):
        print("======= CssCmd.on_command")
        css_path = context
        print(f"css_path: {css_path}")
#        css_path = css_path.strip()
        res, response_body = self._read_binary(css_path)
        if not res:
            return response_body
        return self._response(response_body, CSS_TEXT)



class ErrorCmd(Command):
    def on_command(self, context):
        print("======= ErrorCmd.on_command not yet implemented")
        response_headers = (
            f"HTTP/1.1 200 OK\r\n\r\n"
            "Content-Type: text/html; charset=utf-8\r\n"  # 👈 CHANGED THIS TO text/html
            f"Content-Length: {len(response_body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode('utf-8')
        return response_headers + response_body

class JsCmd(Command):
    def on_command(self, context):
        print("======= JsCmd.on_command")
        js_path = context
        print(f"js_path: {js_path}")
        
        res, response_body = self._read_binary(js_path)
        if not res:
            return response_body
            
        return self._response(response_body, JS_TEXT)



class ImgsCmd(Command):
    def on_command(self, context):
        print("======= ImgsCmd.on_command")
        img_path = context
        print(f"img_path: {img_path}")
        
        res, response_body = self._read_binary(img_path)
        if not res:
            return response_body
            
        return self._response(response_body, IMGS_TEXT)

class CalcCmd(Command):
    def on_command(self, context):
        print("======= CalcCmd.on_command")




class CommandsMngr:
    commands = {INDEX:IndexCmd, CALC:CalcCmd, CSS:CssCmd, JS:JsCmd,IMGS:ImgsCmd, ERROR:ErrorCmd}
    
    @staticmethod
    def get_command(cmd_name):
        print(f"CommandsMngr.__init__, commands: {CommandsMngr.commands} ")
        print(f"CommandsMngr.get_command, cmd_name = {cmd_name} ")
        print(f"CommandsMngr.get_command, commands[cmd_name] = {CommandsMngr.commands[cmd_name]}") 
        # create a new object of concrete command class
        return CommandsMngr.commands[cmd_name]() 
        
