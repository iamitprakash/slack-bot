# Slack Bot

A Python-based Slack bot designed to interact with Slack via the Slack API.

## Features

- Sends messages to Slack channels.
- Can send direct messages.
- Includes a shell script runner for easy deployment/testing.

## Prerequisites

- Python 3.x
- A Slack App with appropriate permissions and tokens.

## Setup

1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone https://github.com/iamitprakash/slack-bot.git
    cd slack-bot
    ```

2.  **Create and activate a virtual environment** (recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    *Note: If a `requirements.txt` is present, run:*
    ```bash
    pip install -r requirements.txt
    ```
    *Otherwise, install necessary packages (e.g., `o slack_sdk` or `slackclient` depending on the implementation).*

4.  **Configuration**:
    - Create a `.env` file in the root directory.
    - Add your Slack tokens and secrets to `.env`:
        ```env
        SLACK_BOT_TOKEN=your-bot-token
        SLACK_APP_TOKEN=your-app-token
        ```

## Usage

You can run the bot using the Python script or the provided shell script.

**Using Python:**
```bash
python app.py
```

**Using Shell Script:**
```bash
./run_bot.sh
```

## Testing

Run the test scripts to verify functionality:
```bash
python simple_test.py
python test_tokens.py
```
