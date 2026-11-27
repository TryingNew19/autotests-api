import asyncio

import websockets

from websockets import ServerConnection

async def echo(websocket: ServerConnection):
    async for message in websocket:
        print(f"Получено сообщение от пользователя: {message}")
        response_template = "{num} Сообщение пользователя: {message_txt}"
        for i in range(5):
            await websocket.send(response_template.format(num=i+1, message_txt=message))

async def main():
    server = await websockets.serve(echo, "localhost", 8765)
    print("WebSocket сервер запущен на ws://localhost:8765")
    await server.wait_closed()

asyncio.run(main())
