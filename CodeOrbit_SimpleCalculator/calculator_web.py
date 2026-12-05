"""CodeOrbit Tech - Task 1: Simple Calculator (opens in your web browser)

Run:  python CodeOrbit_SimpleCalculator_Web.py
A local server starts and your browser opens automatically.
Press Ctrl+C in the terminal to stop.
"""

import json
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8000

# ---------- The web page (HTML + CSS + JS) ----------
PAGE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>CodeOrbit Calculator</title>
<style>
  body { font-family: Arial, sans-serif; background: #0f2d3d; display: flex;
         justify-content: center; align-items: center; height: 100vh; margin: 0; }
  .card { background: #fff; padding: 30px; border-radius: 14px; width: 320px;
          box-shadow: 0 8px 24px rgba(0,0,0,.3); }
  h2 { margin-top: 0; color: #0f2d3d; text-align: center; }
  input, select, button { width: 100%; padding: 10px; margin: 6px 0;
          font-size: 16px; box-sizing: border-box; border-radius: 6px;
          border: 1px solid #ccc; }
  button { background: #1a6b6b; color: #fff; border: none; cursor: pointer; }
  button:hover { background: #145555; }
  #result { margin-top: 12px; font-size: 18px; text-align: center; min-height: 24px; }
  .error { color: #c0392b; } .ok { color: #1a6b6b; font-weight: bold; }
</style>
</head>
<body>
<div class="card">
  <h2>Simple Calculator</h2>
  <input id="a" type="text" placeholder="First number">
  <select id="op">
    <option value="+">Addition (+)</option>
    <option value="-">Subtraction (-)</option>
    <option value="*">Multiplication (*)</option>
    <option value="/">Division (/)</option>
    <option value="%">Modulus (%)</option>
    <option value="**">Power (**)</option>
  </select>
  <input id="b" type="text" placeholder="Second number">
  <button onclick="calculate()">Calculate</button>
  <div id="result"></div>
</div>
<script>
  // Send the numbers to Python and show whatever Python sends back
  async function calculate() {
    const body = { a: document.getElementById('a').value,
                   b: document.getElementById('b').value,
                   op: document.getElementById('op').value };
    const res = await fetch('/calculate', { method: 'POST', body: JSON.stringify(body) });
    const data = await res.json();
    const box = document.getElementById('result');
    if (data.error) { box.className = 'error'; box.textContent = data.error; }
    else { box.className = 'ok'; box.textContent = data.result; }
  }
</script>
</body>
</html>"""


# ---------- Arithmetic functions ----------
def calculate(a, b, op):
    """Perform the chosen operation. Errors are handled by the caller."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b          # raises ZeroDivisionError when b == 0
    if op == "%":
        return a % b          # raises ZeroDivisionError when b == 0
    if op == "**":
        return a ** b
    raise ValueError("Unknown operation")


# ---------- Web server ----------
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass  # keep the terminal clean

    def _send(self, content_type, body):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(body.encode())

    def do_GET(self):
        # Serve the calculator page
        self._send("text/html; charset=utf-8", PAGE)

    def do_POST(self):
        # Read the numbers sent by the browser
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length))

        try:
            a = float(data["a"])
            b = float(data["b"])
            result = calculate(a, b, data["op"])
            reply = {"result": f"{a:g} {data['op']} {b:g} = {result:g}"}
        except ValueError:
            reply = {"error": "Invalid input! Please enter valid numbers."}
        except ZeroDivisionError:
            reply = {"error": "Error: Cannot divide by zero!"}
        except OverflowError:
            reply = {"error": "Error: Result is too large!"}

        self._send("application/json", json.dumps(reply))


def main():
    server = HTTPServer(("localhost", PORT), Handler)
    url = f"http://localhost:{PORT}"
    print(f"Calculator running at {url}  (press Ctrl+C to stop)")
    webbrowser.open(url)          # opens the website automatically
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
