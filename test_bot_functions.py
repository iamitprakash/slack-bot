#!/usr/bin/env python3
"""
Test script for Slack bot functions without Socket Mode
This tests the core functionality of your bot
"""
import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def test_bot_connection():
    """Test if bot can connect to Slack"""
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN not set")
        return False
    
    try:
        client = WebClient(token=bot_token)
        response = client.auth_test()
        print(f"✅ Bot connected successfully!")
        print(f"   Bot ID: {response.get('bot_id', 'N/A')}")
        print(f"   Team: {response.get('team', 'N/A')}")
        print(f"   User: {response.get('user', 'N/A')}")
        return True
    except SlackApiError as e:
        print(f"❌ Bot connection failed: {e.response['error']}")
        return False

def test_send_message():
    """Test sending a message to a channel"""
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN not set")
        return False
    
    # You'll need to replace this with a real channel ID
    # You can get channel IDs from the Slack app
    test_channel = "C1234567890"  # Replace with actual channel ID
    
    try:
        client = WebClient(token=bot_token)
        response = client.chat_postMessage(
            channel=test_channel,
            text="🤖 Test message from your bot! Bot is working correctly."
        )
        print(f"✅ Message sent successfully!")
        print(f"   Message timestamp: {response['ts']}")
        return True
    except SlackApiError as e:
        print(f"❌ Failed to send message: {e.response['error']}")
        print(f"   This might be because the channel ID is invalid or bot doesn't have access")
        return False

def test_list_channels():
    """Test listing channels the bot can access"""
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN not set")
        return False
    
    try:
        client = WebClient(token=bot_token)
        response = client.conversations_list(types="public_channel,private_channel")
        channels = response['channels']
        
        print(f"✅ Found {len(channels)} channels:")
        for channel in channels[:5]:  # Show first 5 channels
            print(f"   - #{channel['name']} (ID: {channel['id']})")
        
        if len(channels) > 5:
            print(f"   ... and {len(channels) - 5} more channels")
        
        return True
    except SlackApiError as e:
        print(f"❌ Failed to list channels: {e.response['error']}")
        return False

def test_bot_info():
    """Test getting bot information"""
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN not set")
        return False
    
    try:
        client = WebClient(token=bot_token)
        response = client.bots_info()
        bot_info = response['bot']
        
        print(f"✅ Bot information:")
        print(f"   Name: {bot_info.get('name', 'N/A')}")
        print(f"   ID: {bot_info.get('id', 'N/A')}")
        print(f"   Deleted: {bot_info.get('deleted', 'N/A')}")
        return True
    except SlackApiError as e:
        print(f"❌ Failed to get bot info: {e.response['error']}")
        return False

def main():
    print("🧪 Testing Slack Bot Functions\n")
    print("=" * 50)
    
    # Test 1: Connection
    print("\n1️⃣ Testing Bot Connection...")
    connection_ok = test_bot_connection()
    
    # Test 2: Bot Info
    print("\n2️⃣ Testing Bot Information...")
    info_ok = test_bot_info()
    
    # Test 3: List Channels
    print("\n3️⃣ Testing Channel Access...")
    channels_ok = test_list_channels()
    
    # Test 4: Send Message (optional - requires valid channel)
    print("\n4️⃣ Testing Message Sending...")
    print("   (Skipping - requires valid channel ID)")
    # message_ok = test_send_message()
    
    print("\n" + "=" * 50)
    print("📊 Test Results:")
    print(f"   Connection: {'✅ Pass' if connection_ok else '❌ Fail'}")
    print(f"   Bot Info: {'✅ Pass' if info_ok else '❌ Fail'}")
    print(f"   Channels: {'✅ Pass' if channels_ok else '❌ Fail'}")
    
    if connection_ok and info_ok:
        print("\n🎉 Your bot is working! The core functionality is ready.")
        print("   To test @mentions and slash commands, you need to:")
        print("   1. Fix the App-Level Token for Socket Mode")
        print("   2. Or set up webhooks for real-time testing")
    else:
        print("\n⚠️  Some tests failed. Check your bot token and permissions.")

if __name__ == "__main__":
    main()
