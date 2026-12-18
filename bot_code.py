
from bale import *

TOKEN = '1851401917:4WRnrGT_eBK7bD1zBSt2nmkNSkglRzvrdI4'
bot = Bot(token=TOKEN)

waiting_for_key = set()


@bot.event
async def on_message(message: Message):

    if message.content == "/start":

        frame = InlineKeyboardMarkup()
        frame.add(
            InlineKeyboardButton(
                'Enter The Key',
                callback_data='Key'
            )
        )

        await message.reply(
            'Hello, I am the notification system for your tour management app. '
            'If you have the bot key, please press the appropriate button. '
            'If you do not, you can obtain the key from the settings section of the app.',
            components=frame
        )

    elif message.content == 'abcd':

        if message.chat.id in waiting_for_key:
            waiting_for_key.remove(message.chat.id)
            await message.reply('Ok')
            return True


@bot.event
async def on_callback(callback):

    if callback.data == 'Key':

        waiting_for_key.add(callback.message.chat.id)

        await callback.message.reply('Enter Your Key:')


bot.run()

