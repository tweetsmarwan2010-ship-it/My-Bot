import logging
import os
from aiohttp import web
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        'مرحباً! أنا بوت تليجرام يعمل.'
    )

async def handle_request(request):
    return web.Response(text='I am alive!')

if __name__ == '__main__':
    application = ApplicationBuilder().token('9101811532:AAEZn7OVadri3g5TJgD4iRHUw0sOrzNPAXI').build()

    start_handler = CommandHandler('start', start)
    application.add_handler(start_handler)

    runner = web.AppRunner(web.Application())

    # Start Telegram bot in the background
    async def run_bot():

        await application.initialize()
        await application.startup()
        await application.run_polling()

    # Setup and web server
    import asyncio
    from threading import Thread

    async def start_web():

        app = web.Application()
        app.add_routes([web.get('/', handle_request)])

        runner = web.AppRunner(app)
        await runner.setup()
        site = web.TCPSite(runner, '0.0.0.0', int(os.environ.get('PORT', 8080)))
        await site.start()

        # Run forever
        await asyncio.Event().wait()

    loop = asyncio.new_event_loop() 
    loop.asyncio.set_event_loop(loop) 

    web_thread = Thread(daemon=True, target=lambda: asyncio.run(start_web()))
    web_thread.start()

    # Keep main thread alive
    application.run_polling()
