#!/usr/bin/env python3
import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def test_bot_token():
    """Test the bot token"""
    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        print("❌ SLACK_BOT_TOKEN not set")
        return False
    
    print(f"🔍 Testing Bot Token: {bot_token[:20]}...")
    
    try:
        client = WebClient(token=bot_token)
        response = client.auth_test()
        print(f"✅ Bot Token is valid! Bot ID: {response['bot_id']}")
        return True
    except SlackApiError as e:
        print(f"❌ Bot Token error: {e.response['error']}")
        return False

def test_app_token():
    """Test the app-level token"""
    app_token = os.environ.get("SLACK_APP_TOKEN")
    if not app_token:
        print("❌ SLACK_APP_TOKEN not set")
        return False
    
    print(f"🔍 Testing App Token: {app_token[:20]}...")
    
    try:
        client = WebClient(token=app_token)
        response = client.apps_connections_open(app_token=app_token)
        print("✅ App Token is valid! Socket Mode connection successful")
        return True
    except SlackApiError as e:
        print(f"❌ App Token error: {e.response['error']}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Slack Tokens...\n")
    
    bot_ok = test_bot_token()
    print()
    app_ok = test_app_token()
    
    print(f"\n📊 Results:")
    print(f"Bot Token: {'✅ Valid' if bot_ok else '❌ Invalid'}")
    print(f"App Token: {'✅ Valid' if app_ok else '❌ Invalid'}")
    
    if bot_ok and app_ok:
        print("\n🎉 All tokens are valid! Your bot should work now.")
    else:
        print("\n⚠️  Please check your tokens in the Slack app dashboard.")
