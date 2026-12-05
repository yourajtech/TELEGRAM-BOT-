
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ChatJoinRequestHandler,
    ContextTypes
)
from telegram import MessageEntity 
from telegram.ext import MessageHandler, filters

TOKEN = ("9107692954:AAHpa-pX23Nqohx9vTYAs1P5sdsszR3lHas")

ADMIN_IDS = [
    6681734846,
    8733217793,
]
# ==========================================
# PREMIUM CUSTOM EMOJI IDs
# ==========================================

EMOJI_IDS = {
    "👋": "6201532578961299649",
    "✅": "6267291337171670780",
    "☠️": "5285535716808342592",
    "❗️": "6296040186098752033",
    "❤️": "6316383788322528052",
    "⚫️": "6296040186098752033",
    "➡️": "6242325856216160999",
    "🔥": "6296040186098752033",
    "💯": "5404451992456156919",
    "❤️‍🔥": "5217848986433502482",
    "🪬": "6296312547154860614",
    "📞": "6170108278941423407",
    "📥": "5271577751701168647",
    "🎉": "5363905353698275608",
}
def premium_parts(parts):
    text = ""
    entities = []
    offset = 0

    for visible_text, emoji_id in parts:
        start = offset
        text += visible_text

        length = len(visible_text.encode("utf-16-le")) // 2

        if emoji_id:
            entities.append(
                MessageEntity(
                    type=MessageEntity.CUSTOM_EMOJI,
                    offset=start,
                    length=length,
                    custom_emoji_id=emoji_id,
                )
            )

        offset += length

    return text, entities


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot is working! 🤖")


async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    request = update.chat_join_request
    user = request.from_user
    chat_id = user.id

    try:


        # 1. Welcome Message - PREMIUM EMOJIS

        parts = [
            ("👋", EMOJI_IDS["👋"]),
            (" 𝐖𝐞𝐥𝐜𝐨𝐦𝐞 ", None),
            (user.first_name, None),

            
            ("\n\n", None),
            ("🎉", EMOJI_IDS["🎉"]),
            (" 𝐀𝐩𝐤𝐚 𝐫𝐞𝐪𝐮𝐞𝐬𝐭 𝐬𝐮𝐜𝐜𝐞𝐬𝐬𝐟𝐮𝐥𝐥𝐲 𝐚𝐚 𝐜𝐡𝐮𝐤𝐚 𝐡𝐚𝐢!", None),
                ("\n\n", None),
                ("🎉", EMOJI_IDS["🎉"]),
                ("𝐓𝐡𝐨𝐝𝐢 𝐝𝐞𝐫 𝐦𝐞 𝐚𝐜𝐜𝐞𝐩𝐭 𝐡𝐨 𝐣𝐚𝐲𝐞𝐠𝐢 ", None),
                ("❤️", EMOJI_IDS["❤️"]),
]

        welcome_text, welcome_entities = premium_parts(parts)

        await context.bot.send_message(
            chat_id=chat_id,
            text=welcome_text,
            entities=welcome_entities
        )

        # 2. Welcome Video
        with open("welcome_10mb.mp4", "rb") as video:        
            await context.bot.send_video(
                chat_id=chat_id,
                video=video
            )
            text=(
                f"𝐈𝐦𝐩𝐨𝐫𝐭𝐚𝐧𝐭\n"
            )
        

        # 3. Audio + Buttons
        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "💎 VIP ACCESS 💎",
                    url="https://t.me/+Qbddg_2ui99lYTY1"
                )
            ],
            [
                InlineKeyboardButton(
                    "💰 LOSS RECOVERY 💰",
                    url="https://t.me/m/dwFyl5jwNDM1"
                )
            ]
        ])

        with open("Important.mp3", "rb") as audio:
            await context.bot.send_voice(
                chat_id=chat_id,
                voice=audio,
                caption=text,
                reply_markup=keyboard
            )

        # 3. Audio + Buttons

            keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "💎 VIP ACCESS 💎",
                    url="https://t.me/+Qbddg_2ui99lYTY1"
                )
            ],
            [
                InlineKeyboardButton(
                    "💰 LOSS RECOVERY 💰",
                    url="https://t.me/m/dwFyl5jwNDM1"
                )
            ]
        ])

        voice_parts = [
            ("𝗟𝗶𝘀𝘁𝗲𝗻 𝗜𝘁 𝗠𝗼𝘀𝘁 𝗜𝗺𝗽𝗼𝗿𝘁𝗮𝗻𝘁", None),
            ("❗️", EMOJI_IDS["❗️"]),
            ("📞", EMOJI_IDS["📞"]),
        ]

        voice_caption, voice_entities = premium_parts(voice_parts)

        with open("Important.mp3", "rb") as audio:
            await context.bot.send_voice(
                chat_id=user.id,
                voice=audio,
                caption=voice_caption,
                caption_entities=voice_entities,
                reply_markup=keyboard
            )

        # 4. APK File - PREMIUM CUSTOM EMOJIS

        parts = [
            ("🪬", EMOJI_IDS["🪬"]),
            ("𝐅𝐔𝐋𝐋 𝐖𝐎𝐑𝐊𝐈𝐍𝐆 𝐏𝐑𝐈𝐕𝐀𝐓𝐄 𝐏𝐀𝐍𝐄𝐋 [𝗔𝗜 𝗔𝗗𝗠𝗜𝗡 𝗣𝗔𝗡𝗘𝗟] ", None),
            ("🔥", EMOJI_IDS["🔥"]),
            ("💯", EMOJI_IDS["💯"]),
            ("\n\n", None),
            ("➡️", EMOJI_IDS["➡️"]),
            (" 𝗖𝗹𝗶𝗰𝗸 𝗔𝗻𝗱 𝗜𝗻𝘀𝘁𝗮𝗹𝗹 ", None),
            ("✅", EMOJI_IDS["✅"]),
            ("\n\n", None),
            ("➡️", EMOJI_IDS["➡️"]),
            (" 𝗙𝘂𝗹𝗹 𝗪𝗼𝗿𝗸𝗶𝗻𝗴 𝗔𝗻𝗱 𝗧𝗲𝘀𝘁𝗲𝗱 ", None),
            ("✅", EMOJI_IDS["✅"]),
            ("\n\n", None),
            ("➡️", EMOJI_IDS["➡️"]),
            (" 𝗜𝗻𝘀𝘁𝗮𝗹𝗹 𝗮𝗻𝗱 𝗰𝗵𝗲𝗰𝗸 ", None),
            ("❤️‍🔥", EMOJI_IDS["❤️‍🔥"]),
            ("✅", EMOJI_IDS["✅"]),
        ]

        caption, caption_entities = premium_parts(parts)

        with open("𝗔𝗜_𝗔𝗗𝗠𝗜𝗡_𝗣𝗔𝗡𝗘𝗟.apk", "rb") as apk:
            await context.bot.send_document(
                chat_id=user.id,
                document=apk,
                caption=caption,
                caption_entities=caption_entities
            )

        print(f"All messages sent successfully to {user.id}")

    except Exception as e:
        print(f"Error for {user.id}: {e}")


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(ChatJoinRequestHandler(welcome))

print("🤖 Bot is running...")
app.run_polling()
