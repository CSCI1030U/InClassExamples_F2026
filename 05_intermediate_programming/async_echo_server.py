import asyncio 

HOST, PORT = '127.0.0.1', 50007
DATA_SIZE = 1024

async def handle(reader, writer):
    addr = writer.get_extra_info('peername')
    print(f'{addr} connected')
    while True:
        data = await reader.read(DATA_SIZE)
        if not data:
            break 
        writer.write(data)
        await writer.drain()
    writer.close()
    print(f'{addr} disconnected')
    
async def main():
    server = await asyncio.start_server(handle, HOST, PORT)
    print(f'Listening on port {PORT}')
    async with server:
        await server.serve_forever()

asyncio.run(main())