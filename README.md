# DiscordDoorBell

A lightweight Python bot that plays a doorbell sound through your local speakers whenever a message is posted in a specific Discord channel. No web server required — just Python running in the background.

## How It Works

The script runs on your computer, connects to Discord, monitors a channel for new messages, and plays a ding-dong doorbell sound through your speakers when one arrives.

## Prerequisites

- Python 3.10+
- A Discord account
- A Discord bot token ([create one here](https://discord.com/developers/applications))

## Discord Bot Setup

1. Go to https://discord.com/developers/applications
2. Click **New Application** and give it a name
3. Go to **Bot** in the left sidebar
4. Click **Reset Token** and copy the token — you'll need it later
5. Scroll down to **Privileged Gateway Intents** and enable **Message Content Intent**
6. Click **Save Changes**
7. Go to **OAuth2 → URL Generator**
8. Under **Scopes**, check `bot`
9. Under **Bot Permissions**, check `Read Messages/View Channels` and `Read Message History`
10. Copy the generated URL, open it in your browser, and invite the bot to your server

To get a Channel ID: enable Developer Mode in Discord settings (App Settings → Advanced → Developer Mode), then right-click the channel and select **Copy Channel ID**.

## Installation

### Windows

```bash
git clone https://github.com/SimonBarnworthy/DiscordDoorBell.git
cd DiscordDoorBell
pip install -r requirements.txt
```

### Linux

```bash
git clone https://github.com/SimonBarnworthy/DiscordDoorBell.git
cd DiscordDoorBell
pip install -r requirements.txt
```

On some Linux distros you may also need system audio libraries for pygame:

```bash
# Debian/Ubuntu
sudo apt install python3-pip python3-dev libsdl2-mixer-2.0-0

# Fedora
sudo dnf install SDL2_mixer python3-devel

# Arch
sudo pacman -S sdl2_mixer
```

## Configuration

1. Copy the example environment file:

```bash
cp .env.example .env
```

2. Edit `.env` and fill in your values:

```
DISCORD_TOKEN=your_bot_token_here
CHANNEL_ID=your_channel_id_here
```

## Generating the Doorbell Sound

A sound generator is included. Run it once to create `doorbell.wav`:

```bash
python generate_doorbell.py
```

You can also replace `doorbell.wav` with any WAV file of your choice.

## Running

```bash
python alert_bot.py
```

You should see:

```
Bot connected as YourBot#1234
Monitoring channel ID: 123456789012345678
Waiting for messages...
```

Send a message in the monitored channel and the doorbell will play through your speakers.

## Running in the Background (Linux)

To keep the bot running after closing the terminal:

```bash
# Using nohup
nohup python alert_bot.py &

# Or using screen
screen -S doorbell
python alert_bot.py
# Press Ctrl+A then D to detach

# Or using tmux
tmux new -s doorbell
python alert_bot.py
# Press Ctrl+B then D to detach
```

## Sharing With a Friend

Multiple people can run the same bot on their own machines using the same bot token. Each person will get local doorbell alerts independently.

What to share with your friend:
- This repository
- The bot token (share securely — never post it publicly)
- The channel ID to monitor

Your friend just needs to:
1. Clone the repo
2. Install dependencies
3. Create their `.env` with the shared token and channel ID
4. Generate the doorbell sound
5. Run the bot

The bot token is shared, but each instance runs independently on each person's machine.

## Project Structure

```
DiscordDoorBell/
├── alert_bot.py          # Main bot script
├── generate_doorbell.py  # Generates the doorbell WAV file
├── doorbell.wav          # Generated sound file (not in repo)
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variable template
├── .env                  # Your config (not in repo)
└── .gitignore
```
