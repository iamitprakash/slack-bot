#!/usr/bin/env python3
"""
Send a message directly to a channel using channel ID
"""
import os
import sys
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def send_message_direct(channel_id, message):
    """Send a message directly to a channel by ID"""
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN not set")
        return False
    
    try:
        client = WebClient(token=bot_token)
        response = client.chat_postMessage(
            channel=channel_id,
            text=message
        )
        print(f"✅ Message sent successfully!")
        print(f"   Channel: {channel_id}")
        print(f"   Message: {message}")
        print(f"   Timestamp: {response['ts']}")
        return True
    except SlackApiError as e:
        print(f"❌ Failed to send message: {e.response['error']}")
        needed = e.response.get('needed') if hasattr(e, 'response') else None
        provided = e.response.get('provided') if hasattr(e, 'response') else None
        if needed:
            print(f"   Needed scope: {needed}")
        if provided:
            print(f"   Provided scopes: {provided}")
        if e.response['error'] == 'channel_not_found':
            print("   The channel ID might be incorrect or bot doesn't have access")
        elif e.response['error'] == 'not_in_channel':
            print("   Bot is not a member of this channel")
        elif e.response['error'] == 'missing_scope':
            print("   Bot is missing required permissions. Add the missing 'needed' scope above and reinstall the app.")
        return False

def main():
    print("📤 Direct Message Sender")
    print("=" * 30)
    
    # Get channel ID from command line or user input
    if len(sys.argv) > 1:
        channel_id = sys.argv[1]
        message = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else "Hello from your Slack bot! 🤖"
    else:
        print("Enter channel ID (e.g., C1234567890): ", end="")
        channel_id = input().strip()
        
        if not channel_id:
            print("❌ Channel ID cannot be empty")
            return
        
        print("Enter message: ", end="")
        message = input().strip()
        
        if not message:
            message = "Hello from your Slack bot! 🤖"
    
    print(f"\n📤 Sending message to channel {channel_id}...")
    print(f"   Message: {message}")
    
    success = send_message_direct(channel_id, message)
    
    if success:
        print(f"\n🎉 Message sent successfully!")
    else:
        print(f"\n❌ Failed to send message")
        print("\n💡 To get channel IDs:")
        print("   1. Go to your Slack workspace")
        print("   2. Right-click on a channel name")
        print("   3. Select 'Copy link'")
        print("   4. The channel ID is in the URL (e.g., /archives/C1234567890)")

if __name__ == "__main__":
    main()
