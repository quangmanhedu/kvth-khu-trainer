import functools,http.server,socketserver
class MC(http.server.ThreadingHTTPServer):
    def server_bind(self): socketserver.TCPServer.server_bind(self); self.server_name='x'; self.server_port=8123   # bỏ bước tra tên máy, trên Mac rất lâu
MC(('127.0.0.1',8123),functools.partial(http.server.SimpleHTTPRequestHandler,directory='trang')).serve_forever()
