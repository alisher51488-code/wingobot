from telegram import Bot
import asyncio

# Details
TOKEN = "8862811936:AAFbJXC2cqr97ys62ydWuvOlf1VX9THVm1A"
CHAT_ID = "-1003955052030"

bot = Bot(token=TOKEN)

# Bot State Variables
history = []
current_stage = 1
last_prediction = "BIG"

async def send_signal_msg(prediction, is_win=None):
    global current_stage
    
    # Emojis aur clean layout fix
    if is_win is True:
        status_text = "✅ LAST ROUND: SUCCESS WIN ✅\n✨ Stage Reset to Level 1 ✨\n\n"
    elif is_win is False:
        status_text = f"❌ LAST ROUND: LOSS ❌\n📈 Moving to Next Level 📈\n\n"
    else:
        status_text = "🚀 WINGO ADVANCE COMMON TREND BOT ACTIVE 🚀\n\n"

    msg = (
        f"{status_text}"
        "🎯 WINGO 1-MIN LIVE SIGNAL 🎯\n\n"
        f"🔮 Prediction: {prediction}\n"
        f"📈 Level: Stage {current_stage}\n"
        "⏰ Game: 1-Min Wingo"
    )
    
    async with bot:
        await bot.send_message(chat_id=CHAT_ID, text=msg)

async def main():
    global current_stage, last_prediction, history
    print("Common Trend 7-Stage Bot Active...")
    await send_signal_msg(last_prediction)
    
    offset = None
    while True:
        try:
            async with bot:
                updates = await bot.get_updates(offset=offset, timeout=10)
                
            for update in updates:
                offset = update.update_id + 1
                if not update.message or not update.message.text:
                    continue
                
                if update.message.chat.type != "private":
                    continue
                    
                text = update.message.text.upper().strip()
                actual_result = None
                
                if text == "/B":
                    actual_result = "BIG"
                elif text == "/S":
                    actual_result = "SMALL"
                else:
                    continue
                
                # 1. Win/Loss and 7-Stage Verification
                is_win = (actual_result == last_prediction)
                
                if is_win:
                    current_stage = 1
                else:
                    current_stage = current_stage + 1 if current_stage < 7 else 1
                
                # History Save (Last 5 rounds)
                history.append(actual_result)
                if len(history) > 5:
                    history.pop(0)
                
                # 2. AAPKE PATTERN KE MUTABIQ TREND CALCULATION
                if len(history) >= 3 and history[-1] == "SMALL" and history[-2] == "SMALL" and history[-3] == "BIG":
                    # Pattern Match: Big -> Small -> Small (Double Cut) -> Next should break to BIG
                    next_prediction = "BIG"
                elif len(history) >= 3 and history[-1] == "BIG" and history[-2] == "BIG" and history[-3] == "BIG":
                    # Pattern Match: Big -> Big -> Big (Lambi Dragon Line) -> Follow the Line
                    next_prediction = "BIG"
                elif len(history) >= 3 and history[-1] == "SMALL" and history[-2] == "SMALL" and history[-3] == "SMALL":
                    # Pattern Match: Small -> Small -> Small (Lambi Line) -> Follow the Line
                    next_prediction = "SMALL"
                elif len(history) >= 2 and history[-1] != history[-2]:
                    # Single Cut Trend (Alternating)
                    next_prediction = "SMALL" if actual_result == "BIG" else "BIG"
                else:
                    # Default Market Multi-Trend Choice
                    next_prediction = actual_result
                
                # Update and Send Signal
                last_prediction = next_prediction
                await send_signal_msg(next_prediction, is_win=is_win)
                
                async with bot:
                    await update.message.reply_text(f"✅ Group mein Stage {current_stage} bhej diya!")
                
        except Exception as e:
            print("Error:", e)
        await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())
 "Commit changes"
