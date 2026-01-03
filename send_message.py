#!/usr/bin/env python3
"""
Send a message to a Slack channel using your bot
"""
import os
import sys
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def list_channels():
    """List available channels"""
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN not set")
        return []
    
    try:
        client = WebClient(token=bot_token)
        response = client.conversations_list(types="public_channel,private_channel")
        return response['channels']
    except SlackApiError as e:
        print(f"❌ Error listing channels: {e.response['error']}")
        return []

def send_message_to_channel(channel_id, message):
    """Send a message to a specific channel"""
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
        return False

def main():
    print("📤 Slack Bot Message Sender")
    print("=" * 40)
    
    # Try to list channels first
    print("🔍 Looking for available channels...")
    channels = list_channels()
    
    if not channels:
        print("❌ No channels found or missing permissions.")
        print("   Please add 'channels:read' scope to your bot permissions.")
        print("   Go to: api.slack.com/apps → Your App → OAuth & Permissions")
        return
    
    print(f"✅ Found {len(channels)} channels:")
    for i, channel in enumerate(channels[:10]):  # Show first 10 channels
        channel_name = channel.get('name', 'unknown')
        channel_id = channel.get('id', 'unknown')
        is_private = channel.get('is_private', False)
        private_indicator = " (private)" if is_private else ""
        print(f"   {i+1}. #{channel_name}{private_indicator} - {channel_id}")
    
    if len(channels) > 10:
        print(f"   ... and {len(channels) - 10} more channels")
    
    # Get channel selection from user
    print("\n📝 Select a channel to send message to:")
    print("   Enter channel number (1-{}) or channel ID: ".format(min(10, len(channels))), end="")
    
    try:
        selection = input().strip()
        
        # Try to parse as number first
        try:
            channel_index = int(selection) - 1
            if 0 <= channel_index < len(channels):
                selected_channel = channels[channel_index]
                channel_id = selected_channel['id']
                channel_name = selected_channel.get('name', 'unknown')
            else:
                print("❌ Invalid channel number")
                return
        except ValueError:
            # Treat as channel ID
            channel_id = selection
            channel_name = "selected channel"
        
        # Get message from user
        print(f"\n💬 Enter message to send to #{channel_name}:")
        message = input("   Message: ").strip()
        
        if not message:
            print("❌ Message cannot be empty")
            return
        
        # Send the message
        print(f"\n📤 Sending message to #{channel_name}...")
        success = send_message_to_channel(channel_id, message)
        
        if success:
            print(f"\n🎉 Message sent successfully to #{channel_name}!")
        else:
            print(f"\n❌ Failed to send message to #{channel_name}")
            
    except KeyboardInterrupt:
        print("\n\n👋 Cancelled by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
