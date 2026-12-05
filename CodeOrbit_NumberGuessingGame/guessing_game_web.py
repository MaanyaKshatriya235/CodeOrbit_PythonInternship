"""CodeOrbit Tech - Task 3: Number Guessing Game (opens in your web browser)

Run:  python CodeOrbit_NumberGuessingGame_Web.py
A local server starts and your browser opens automatically.
Press Ctrl+C in the terminal to stop.
"""

import json
import random
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8001
LOW, HIGH = 1, 100

# Game state is kept in Python
game = {"secret": random.randint(LOW, HIGH), "attempts": 0, "rounds": 1, "best": None}

PAGE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>CodeOrbit Guessing Game</title>
<style>
  body { font-family: Arial, sans-serif; background: #0f2d3d; display: flex;
         justify-content: center; align-items: center; height: 100vh; margin: 0; }
  .card { background: #fff; padding: 30px; border-radius: 14px; width: 340px;
          box-shadow: 0 8px 24px rgba(0,0,0,.3); text-align: center; }
  h2 { margin-top: 0; color: #0f2d3d; }
  input, button { width: 100%; padding: 10px; margin: 6px 0; font-size: 16px;
          box-sizing: border-box; border-radius: 6px; border: 1px solid #ccc; }
  button { background: #1a6b6b; color: #fff; border: none; cursor: pointer; }
  button:hover { background: #145555; }
  #msg { font-size: 18px; min-height: 26px; margin: 10px 0; font-weight: bold; }
  #stats { color: #555; font-size: 14px; }
  #again { display: none; background: #0f2d3d; }
</style>
</head>
<body>
<div class="card">
  <h2>Guess the Number</h2>
  <p>I'm thinking of a number between 1 and 100.</p>
  <input id="guess" type="text" placeholder="Enter your guess">
  <button id="go" onclick="sendGuess()">Guess</button>
  <div id="msg"></div>
  <div id="stats">Attempts: 0 | Round: 1</div>
  <button id="again" onclick="newRound()">Play another round</button>
</div>
<script>
  async function post(path, body) {
    const res = await fetch(path, { method: 'POST', body: JSON.stringify(body || {}) });
    return res.json();
  }
  function show(d) {
    document.getElementById('msg').textContent = d.message;
    document.getElementById('stats').textContent =
      'Attempts: ' + d.attempts + ' | Round: ' + d.rounds +
      (d.best ? ' | Best: ' + d.best : '');
    const won = d.won === true;
    document.getElementById('again').style.display = won ? 'block' : 'none';
    document.getElementById('go').disabled = won;
  }
  async function sendGuess() {
    const box = document.getElementById('guess');
    show(await post('/guess', { guess: box.value }));
    box.value = ''; box.focus();
  }
  async function newRound() {
    show(await post('/new'));
  }
  document.getElementById('guess').addEventListener('keydown',
    e => { if (e.key === 'Enter') sendGuess(); });
</script>
</body>
</html>"""


def status(message, won=False):
    """Build the reply sent back to the browser."""
    return {"message": message, "won": won, "attempts": game["attempts"],
            "rounds": game["rounds"], "best": game["best"]}


def make_guess(text):
    """Check a guess and return a hint (too high / too low / correct)."""
    try:
        guess = int(text)
    except ValueError:
        return status("Please enter a valid whole number.")

    game["attempts"] += 1          # count the attempt

    if guess < game["secret"]:
        return status("Too low! Try again.")
    if guess > game["secret"]:
        return status("Too high! Try again.")

    # Correct guess: update best score
    if game["best"] is None or game["attempts"] < game["best"]:
        game["best"] = game["attempts"]
    return status(f"Correct! You took {game['attempts']} attempt(s).", won=True)


def new_round():
    """Start another round with a fresh secret number."""
    game["secret"] = random.randint(LOW, HIGH)
    game["attempts"] = 0
    game["rounds"] += 1
    return status("New round! Make your guess.")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, content_type, body):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(body.encode())

    def do_GET(self):
        self._send("text/html; charset=utf-8", PAGE)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length) or "{}")

        if self.path == "/guess":
            reply = make_guess(data.get("guess", ""))
        else:
            reply = new_round()

        self._send("application/json", json.dumps(reply))


def main():
    server = HTTPServer(("localhost", PORT), Handler)
    url = f"http://localhost:{PORT}"
    print(f"Game running at {url}  (press Ctrl+C to stop)")
    webbrowser.open(url)          # opens the website automatically
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
