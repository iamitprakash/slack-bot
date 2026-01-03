#!/bin/bash
set -euo pipefail

# Load environment variables from .env if present
if [ -f .env ]; then
  # shellcheck disable=SC2046
  export $(grep -E '^(SLACK_BOT_TOKEN|SLACK_APP_TOKEN)=' .env | xargs)
fi

if [ -z "${SLACK_BOT_TOKEN:-}" ] || [ -z "${SLACK_APP_TOKEN:-}" ]; then
  echo "Missing SLACK_BOT_TOKEN or SLACK_APP_TOKEN. Export them or add to .env"
  exit 1
fi

source venv/bin/activate
python app.py
    export SLACK_BOT_TOKEN='xoxb-your-token-here'
    ```
    File: `/Users/amitprakash/Desktop/slack-bot/run_bot.sh`
  - Or export in your current shell instead of editing the file:
    ```bash
    source venv/bin/activate
    export SLACK_BOT_TOKEN='xoxb-your-token-here'
    ```

- Socket Mode token (only if you regenerate it):
  - If you made a new App-Level Token, also update:
    ```bash
    export SLACK_APP_TOKEN='xapp-your-app-token-here'
    ```
    in `run_bot.sh` or your shell.

- Channel membership:
  - In the channel `https://amitpraksh.slack.com/archives/C09MUHX3TLY`, run: `/invite @amit-bot`

### Verify and send

```bash
source venv/bin/activate
python test_tokens.py          # Should show Bot Token: ✅ Valid
python send_direct.py C09MUHX3TLY "Hello from my bot! 🤖"
```

You don’t need to change `send_direct.py` or `app.py` for this; it’s just scopes + tokens + channel membership.