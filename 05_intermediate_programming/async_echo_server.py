import asyncio 

HOST, PORT = '127.0.0.1', 50007
DATA_SIZE = 1024

async def handle(reader, writer):
    # get the client's address and port
    addr = writer.get_extra_info('peername')
    print(f'{addr} connected')
    while True:
        # wait for client's data
        data = await reader.read(DATA_SIZE)

        # no data -> client is disconnected
        if not data:
            break 

        # write data (and wait for it to send)
        writer.write(data)
        await writer.drain()
    writer.close()
    print(f'{addr} disconnected')
    
async def main():
    # create a socket and tell it what function will handle incoming connections
    server = await asyncio.start_server(handle, HOST, PORT)
    print(f'Listening on port {PORT}')
    async with server:
        # continuously wait for connections and handle them
        await server.serve_forever()

asyncio.run(main())