from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import openai

app = FastAPI()

# OpenAI API Key
openai.api_key = "YOUR_OPENAI_API_KEY"

html = """<html>
<head>
    <title>AI Voice Assistant</title>
</head>
<body>
<h1>AI Voice Assistant</h1>
<form action="" onsubmit="sendMessage(); return false;">
    <input type="text" id="message" placeholder="Type your message...">
    <button type="submit">Send</button>
</form>
<script>
    var ws = new WebSocket("ws://localhost:8000/ws");
    ws.onmessage = function(event) {
        const messages = document.createElement('div');
        messages.innerHTML = event.data;
        document.body.appendChild(messages);
    };

    function sendMessage() {
        const input = document.getElementById('message');
        ws.send(input.value);
        input.value = '';
    }
</script>
</body>
</html>"""

@app.get("/")
async def get():
    return HTMLResponse(html)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        response = await openai.ChatCompletion.create(
            model="gpt-4", 
            messages=[{"role": "user", "content": data}]
        )
        await websocket.send_text(response['choices'][0]['message']['content'])
