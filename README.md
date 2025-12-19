# InnerDrew

A Slack bot that represents Drew's intrusive thoughts. It monitors Drew's messages and provides unsolicited advice in two scenarios:

1. **Game Purchase Enablement**: When Drew asks about buying a game under $20, it encourages him to just buy it
2. **PC Building Advocacy**: When Drew complains about Mac gaming compatibility, it suggests he build a PC

## Setup

### 1. Create Slack App

1. Go to https://api.slack.com/apps and create a new app
2. Enable **Socket Mode** (Settings → Socket Mode)
3. Create an App-Level Token with `connections:write` scope
4. Add Bot Token Scopes:
   - `chat:write`
   - `channels:history`
   - `groups:history`
   - `im:history`
   - `mpim:history`
5. Subscribe to bot events:
   - `message.channels`
   - `message.groups`
   - `message.im`
   - `message.mpim`
6. Install the app to your workspace

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your credentials:
- `SLACK_BOT_TOKEN`: Bot User OAuth Token (starts with `xoxb-`)
- `SLACK_APP_TOKEN`: App-Level Token (starts with `xapp-`)
- `ANTHROPIC_API_KEY`: Claude API key (starts with `sk-ant-`)
- `DREW_USER_ID`: Drew's Slack user ID (starts with `U`)

### 3. Install Dependencies

```bash
uv sync
```

### 4. Run the Bot

```bash
uv run innerdrew
```

## macOS LaunchAgent (Auto-start)

To run the bot automatically on login:

1. Copy to LaunchAgents:
   ```bash
   cp com.innerdrew.plist ~/Library/LaunchAgents/
   ```
2. Load the agent:
   ```bash
   launchctl load ~/Library/LaunchAgents/com.innerdrew.plist
   ```

### LaunchAgent Commands

```bash
# Start
launchctl load ~/Library/LaunchAgents/com.innerdrew.plist

# Stop
launchctl unload ~/Library/LaunchAgents/com.innerdrew.plist

# Check status
launchctl list | grep innerdrew

# View logs
tail -f /tmp/innerdrew.log
tail -f /tmp/innerdrew.err
```

**Note:** The plist is pre-configured for the current project path. If you move the project, update `WorkingDirectory` and the `uv` path in `com.innerdrew.plist`.

## Testing

Set `DREW_USER_ID` to your own user ID temporarily and post test messages:

- "Should I buy Balatro? It's $15 on Steam" → Game purchase response
- "Ugh, this game doesn't support Mac" → PC building response
- "This game is $25 on sale" → No response (over $20)
- "I love my Mac" → No response (no complaint)

## Trigger Logic

### Game Purchase Trigger
- Message contains a price under $20
- Message contains game-related keywords (game, buy, steam, etc.)

### Mac Complaint Trigger
- Message contains Mac-related terms (mac, macos, m1, etc.)
- Message contains complaint indicators (doesn't work, frustrated, etc.)
