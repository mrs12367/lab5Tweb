from http.server import HTTPServer, CGIHTTPRequestHandler

PORT = 8000

handler = CGIHTTPRequestHandler
handler.cgi_directories = ["/cgi-bin", "/Lab5/cgi-bin"]   # adaugă ambele

print(f"🚀 Server CGI pornit pe http://localhost:{PORT}")
print("Încearcă: http://localhost:8000/piese_auto.html")

server = HTTPServer(("", PORT), handler)
server.serve_forever()