# Binance Testnet Trading Bot - Application Task

A robust Python CLI tool designed to interact with the Binance Testnet API.

## Core Features
- **Order Types:** Full support for MARKET and LIMIT orders.
- **Security:** Environment variable management via `.env` and `.gitignore`.
- **Logging:** Structured logging to `bot_activity.log` for audit trails.
- **UX:** Interactive terminal prompts using `questionary`.

## Setup & Run
1. Install dependencies: `pip install -r requirements.txt`
2. Add your API credentials to the `.env` file.
3. Run the bot: `python cli.py`

## Assumptions
- Developed and tested using the Binance Spot Testnet (testnet.binance.vision) for high reliability during the evaluation period.