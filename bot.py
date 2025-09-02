import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, BotCommand
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.constants import ParseMode
from products import PRODUCTS

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Bot token from environment variable (required for deployment)
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    welcome_text = """
🌿 *Добро пожаловать в Food&Fitness Club!* 🌿

Онлайн-комьюнити, где забота о теле, питании и самочувствии становится твоей новой нормой. Здесь ты найдешь регулярные тренировки, системный подход к питанию и поддержку единомышленниц.

Если на ЗОЖ "нет времени" — мы точно тебе подходим.

Используйте /products чтобы посмотреть наши предложения, или /help для получения информации.

Давайте начнём ваше преображение уже сегодня! 💪
    """
    
    await update.message.reply_text(
        welcome_text,
        parse_mode=ParseMode.MARKDOWN
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    help_text = """
🤖 *Команды бота:*

/start - Приветственное сообщение
/products - Посмотреть все продукты
/help - Показать эту справку

💡 *Как использовать:*
1. Используйте /products чтобы увидеть каталог
2. Нажмите на любой продукт для просмотра деталей
3. Используйте кнопку оплаты для покупки

По вопросам обращайтесь @dudnikon
    """
    
    await update.message.reply_text(
        help_text,
        parse_mode=ParseMode.MARKDOWN
    )

async def show_products(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Display first product in carousel style."""
    # Start with the first product
    product_ids = list(PRODUCTS.keys())
    await show_product_carousel(update.message, 0, is_message=True)

async def show_product_carousel(message_or_query, product_index: int, is_message: bool = False) -> None:
    """Show product in carousel format with navigation."""
    product_ids = list(PRODUCTS.keys())
    product_id = product_ids[product_index]
    product = PRODUCTS[product_id]
    
    # Create product detail message with counter
    total_products = len(product_ids)
    current_number = product_index + 1
    
    product_text = f"""
🥗 *{product['name']}* ({current_number}/{total_products})

📝 *Описание:*
{product['description']}

✨ *Преимущества:*
{product['benefits']}

📦 *Что включено:*
{product['includes']}

💰 *Цена:* {product['price']} руб.
    """
    
    # Create navigation keyboard
    keyboard = []
    
    # Payment button
    keyboard.append([InlineKeyboardButton(f"💳 Оформить подписку - {product['price']} руб.", url=product['payment_url'])])
    
    # Navigation buttons
    nav_buttons = []
    if product_index > 0:
        nav_buttons.append(InlineKeyboardButton("⬅️ Назад", callback_data=f"carousel_{product_index-1}"))
    if product_index < len(product_ids) - 1:
        nav_buttons.append(InlineKeyboardButton("Далее ➡️", callback_data=f"carousel_{product_index+1}"))
    
    if nav_buttons:
        keyboard.append(nav_buttons)
    
    # Contact button
    keyboard.append([InlineKeyboardButton("ℹ️ Связаться с нами", url="https://t.me/dudnikon")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if is_message:
        await message_or_query.reply_text(
            product_text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.MARKDOWN
        )
    else:
        await message_or_query.edit_message_text(
            product_text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.MARKDOWN
        )

async def carousel_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle carousel navigation callbacks."""
    query = update.callback_query
    await query.answer()
    
    # Extract product index from callback data
    product_index = int(query.data.split('_')[1])
    
    await show_product_carousel(query, product_index, is_message=False)


async def post_init(application: Application) -> None:
    """Set up bot menu after initialization."""
    bot_commands = [
        BotCommand("start", "Добро пожаловать в клуб"),
        BotCommand("products", "Посмотреть продукты"),
        BotCommand("help", "Помощь и информация")
    ]
    await application.bot.set_my_commands(bot_commands)

def main() -> None:
    """Start the bot."""
    if not BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN environment variable not set!")
        return
    
    # Create the Application
    application = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("products", show_products))
    application.add_handler(CallbackQueryHandler(carousel_callback, pattern="^carousel_"))
    
    # Run the bot until the user presses Ctrl-C
    logger.info("Запуск бота Наташи...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
