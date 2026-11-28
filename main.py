"""Local-only review workspace, preserving the original three Ollama models."""
import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent / "public"
MODELS = {"innovation": "llama3.2", "technical": "phi4-mini", "research": "gemma3:4b"}

def generate(role, messages):
    if role not in MODELS:
        raise ValueError("Unknown role")
    if not isinstance(messages, list) or len(messages) != 2:
        raise ValueError("Invalid messages")
    for message, expected in zip(messages, ("system", "user")):
        if not isinstance(message, dict) or message.get("role") != expected or not isinstance(message.get("content"), str) or not 1 <= len(message["content"]) <= 16000:
            raise ValueError("Invalid message")
    payload = json.dumps({"model": MODELS[role], "messages": messages, "stream": False, "options": {"num_predict": 450, "temperature": 0.2, "num_ctx": 8192}, "keep_alive": 0}).encode()
    req = Request("http://127.0.0.1:11434/api/chat", data=payload, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=180) as response:
        text = json.load(response)["message"]["content"]
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Empty model response")
    return text[:12000]

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def log_message(self, *args):
        pass
    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
    def respond(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def host_ok(self):
        return self.headers.get("Host") in (f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}")
    def do_GET(self):
        if not self.host_ok():
            return self.respond(403, {"error": "Forbidden host"})
        if self.path == "/api/status":
            return self.respond(200, {"ollama": True})
        return super().do_GET()
    def do_POST(self):
        if not self.host_ok() or self.headers.get("Origin") != "http://" + self.headers.get("Host", ""):
            return self.respond(403, {"error": "Forbidden origin"})
        if self.path != "/api/generate":
            return self.respond(404, {"error": "Not found"})
        if self.headers.get_content_type() != "application/json":
            return self.respond(415, {"error": "JSON required"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 65536:
                return self.respond(413, {"error": "Invalid size"})
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("Invalid request")
            role, messages = data.get("role"), data.get("messages")
            if not isinstance(role, str):
                raise ValueError("Invalid role")
            text = generate(role, messages)
        except (ValueError, UnicodeError):
            return self.respond(400, {"error": "Invalid review request or empty response"})
        except (OSError, KeyError, TypeError):
            return self.respond(503, {"error": "Ollama unavailable. Check that the selected model is installed."})
        self.respond(200, {"text": text})

def main():
    with ThreadingHTTPServer(("127.0.0.1", int(os.getenv("PORT", "7860"))), Handler) as server:
        print(f"AI Project Review Board: http://127.0.0.1:{server.server_port}")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()
