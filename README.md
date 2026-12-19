# Crash Predictor

A research and experimentation project exploring crash-game outcome patterns, statistical analysis, and Telegram-based research logging.

## Security

Telegram bots read credentials from the `TELEGRAM_BOT_TOKEN` environment variable. Never commit `.env` files or real bot tokens. See `.env.example` for the required variable name.

## Disclaimer

This project is for educational and statistical research only. Crash-game outcomes are random; historical data and models cannot reliably predict future rounds or guarantee profits.

## Setup

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
```

Set `TELEGRAM_BOT_TOKEN` only if running a Telegram bot. Review individual scripts before execution and use your own lawful data sources.
