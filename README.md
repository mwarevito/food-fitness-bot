# Nata's Nutrition Bot 🌿

A Telegram bot for nutritionists to showcase and sell their products with integrated payment processing.

## Features

- **Product Catalog**: Display products with names, descriptions, and prices
- **Interactive Interface**: Easy-to-use inline keyboards for navigation
- **Payment Integration**: Direct links to payment processors
- **Professional Design**: Clean, modern interface with emojis and formatting
- **Contact Integration**: Direct link to nutritionist's Telegram

## Setup Instructions

### 1. Create Telegram Bot
1. Message [@BotFather](https://t.me/BotFather) on Telegram
2. Use `/newbot` command
3. Follow instructions to create your bot
4. Save the bot token provided

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
1. Copy `.env.example` to `.env`
2. Add your bot token to `.env`:
   ```
   TELEGRAM_BOT_TOKEN=your_actual_bot_token_here
   ```

### 4. Setup Payment URLs
1. Create accounts with payment processors (Stripe, PayPal, etc.)
2. Generate payment links for each product
3. Update the `payment_url` fields in `products.py`

### 5. Customize Products
Edit `products.py` to add/modify your actual products:
- Update product names, descriptions, and prices
- Add your real payment processor URLs
- Customize benefits and includes sections

### 6. Run the Bot
```bash
python bot.py
```

## Bot Commands

- `/start` - Welcome message
- `/products` - Browse product catalog
- `/help` - Show help information

## File Structure

```
├── bot.py              # Main bot application
├── products.py         # Product catalog configuration
├── requirements.txt    # Python dependencies
├── .env.example       # Environment configuration template
└── README.md          # This file
```

## Payment Integration

The bot uses external payment processors. Supported options:
- **Stripe**: Create payment links at [stripe.com](https://stripe.com)
- **PayPal**: Generate payment buttons at [paypal.com](https://paypal.com)
- **Square**: Create payment links at [squareup.com](https://squareup.com)

## Customization

### Adding New Products
1. Open `products.py`
2. Add new entries to the `PRODUCTS` dictionary
3. Include all required fields: name, description, price, payment_url

### Modifying Messages
Edit the text in `bot.py` functions:
- `start()` - Welcome message
- `help_command()` - Help text
- `show_products()` - Product catalog header

## Support

For technical issues or customization help, contact the bot developer.
For nutrition questions, users should contact the nutritionist directly through the bot.
