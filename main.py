#!/usr/local/bin/python
import os

import configparser
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

from urllib.request import urlopen
import re as r

config = configparser.ConfigParser()
config.read("override.ini")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles /start command."""
    await update.message.reply_text("Hi! I'm alive and listening 👀")


async def return_public_ip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Returns public ip of machine on /ip command"""
    data = str(urlopen('http://checkip.dyndns.com/').read())
    public_ip = r.compile(r'Address: (\d+\.\d+\.\d+\.\d+)').search(data).group(1)

    await update.message.reply_text(public_ip)


def main():
    """
    Handles the initial launch of the program (entry point).
    """
    token = config.get('DEFAULT', 'BOT_TOKEN')
    application = Application.builder().token(token).concurrent_updates(True).read_timeout(30).write_timeout(30).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("ip", return_public_ip))

    print("Telegram Bot started!", flush=True)
    application.run_polling()


if __name__ == '__main__':
    main()