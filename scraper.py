
import asyncio
from telethon import TelegramClient, events
import requests


# Telegram API credentials
api_id = 22440050
api_hash = "3c42ecc0214771d3faaca62e84bec06f"


# Local session file (stores login)
client = TelegramClient("session", api_id, api_hash)


# Hosted n8n webhook (fix double slash)
n8n_webhook = "https://n8n.harshit.codes/webhook/job"

n8n_webhook = "https://n8n.harshit.codes/webhook-test/job"

@client.on(events.NewMessage(chats=["@delhidoctors"]))
async def handler(event):
    message_text = event.message.message or ""
    payload = {"text": message_text}
    try:
        response = requests.post(n8n_webhook, json=payload, timeout=10)
        response.raise_for_status()
        print(f"Sent to n8n: {message_text[:50]}...")
    except requests.RequestException as e:
        print(f"Error sending to n8n: {e}")


async def main():
    await client.start()
    print("Listening for messages...")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
