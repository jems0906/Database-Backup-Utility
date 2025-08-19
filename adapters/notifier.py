
import os
from slack_sdk import WebClient

def send_slack_notification(message):
    token = os.getenv("SLACK_BOT_TOKEN")
    channel = os.getenv("SLACK_CHANNEL")
    if not token or not channel:
        raise ValueError("SLACK_BOT_TOKEN and SLACK_CHANNEL environment variables must be set.")
    client = WebClient(token=token)
    client.chat_postMessage(channel=channel, text=message)
