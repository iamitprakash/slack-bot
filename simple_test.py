#!/usr/bin/env python3
"""
Simple test to verify bot can send messages
"""
import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def test_simple_message():
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN not set")
        return
    
    # Get a channel ID first
    try:
        client = WebClient(token=bot_token)
        
        # Try to get channels (this might fail due to missing scopes)
        try:
            response = client.conversations_list(limit=1)
            if response['channels']:
                channel_id = response['channels'][0]['id']
                channel_name = response['channels'][0]['name']
                print(f"📢 Testing with channel: #{channel_name}")
                
                # Send test message
                response = client.chat_postMessage(
                    channel=channel_id,
                    text="🤖 Hello! This is a test message from your Slack bot. Bot is working correctly!"
                )
                print(f"✅ Test message sent successfully!")
                print(f"   Message timestamp: {response['ts']}")
            else:
                print("❌ No channels found. Add 'channels:read' scope to your bot.")
        except SlackApiError as e:
            if e.response['error'] == 'missing_scope':
                print("❌ Missing 'channels:read' scope. Please add it to your bot permissions.")
            else:
                print(f"❌ Error: {e.response['error']}")
                
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    print("🧪 Simple Bot Test")
    print("=" * 30)
    test_simple_message()
