from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
import os

# Set environment variables before running this file:
# export SLACK_BOT_TOKEN='xoxb-your-bot-token'
# export SLACK_APP_TOKEN='xapp-your-app-token'

app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

# 1️⃣ Respond to @mentions
@app.event("app_mention")
def mention_handler(event, say):
    user = event["user"]
    say(f"Hi there, <@{user}>! 👋")

# 2️⃣ Slash command /hello
@app.command("/hello")
def handle_hello(ack, say, command):
    ack()
    user = command["user_name"]
    say(f"Hello {user}, welcome to Slack Bot!")

# 3️⃣ Simple message reaction
@app.message("hello")
def message_hello(message, say):
    user = message["user"]
    say(f"Hey <@{user}>! Hope you're having a great day ☀️")

if __name__ == "__main__":
    handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    handler.start()