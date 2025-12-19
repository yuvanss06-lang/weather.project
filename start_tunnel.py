from pyngrok import ngrok

# open a http tunnel on 8000
public_url = ngrok.connect(8000)
print('Public URL:', public_url)
# keep process running to maintain tunnel
try:
    print('Tunnel running; press Ctrl+C to exit')
    ngrok.process.keep_alive()
except KeyboardInterrupt:
    ngrok.disconnect(public_url)
    print('Tunnel stopped')
