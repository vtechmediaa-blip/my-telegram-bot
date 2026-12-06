from pyrogram import Client, filters
import time
import asyncio
import os

api_id = 32589773
api_hash = "c2e09410354e3ad395a84449e5e0aa92"

app = Client("my_session", api_id=api_id, api_hash=api_hash)

# 👉 आपका सोर्स और डेस्टिनेशन चैनल
SOURCE_CHANNEL = -1003794517778  
MY_CHANNEL_LINK = "https://t.me/+IwA-qxUxDpM4ZWVl"      

@app.on_message(filters.chat(SOURCE_CHANNEL))
async def forward_all_messages(client, message):
    file_path = None
    try:
        target_chat = await client.get_chat(MY_CHANNEL_LINK)
        
        # 1. टेक्स्ट, कैप्शन और प्रीमियम इमोजी/एंटिटीज़ निकालना
        text = message.text or message.caption or ""
        entities = message.entities or message.caption_entities or []
        
        if text:
            old_link = "https://broker-qx.pro/sign-up/?lid=2433596"
            new_link = "https://u3.shortink.io/register?utm_campaign=870020&utm_source=affiliate&utm_medium=sr&a=pd0IZfrCLODgAp&al=1804173&ac=lucifer&cid=986401&code=WELCOME50"
            
            old_user = "@veyron_trader"
            new_user = "@TradesWithLucifer01"
            
            text = text.replace(old_link, new_link)
            text = text.replace(old_user, new_user)
            
        # 2. मीडिया हैंडलिंग (A to Z Media, Stickers & Files)
        if message.media:
            # अगर स्टिकर है, तो डायरेक्ट टेलीग्राम कॉपी मेथड का उपयोग करें (यह सबसे सुरक्षित है)
            if message.sticker:
                await client.copy_message(
                    chat_id=target_chat.id,
                    from_chat_id=message.chat.id,
                    message_id=message.id
                )
                return

            # बाकी सभी मीडिया फाइलों को डाउनलोड करके भेजना
            file_path = await client.download_media(message)
            
            if message.photo:
                await client.send_photo(
                    chat_id=target_chat.id, 
                    photo=file_path, 
                    caption=text if text else message.caption, 
                    caption_entities=entities
                )
            elif message.video:
                await client.send_video(
                    chat_id=target_chat.id, 
                    video=file_path, 
                    caption=text if text else message.caption, 
                    caption_entities=entities, 
                    supports_streaming=True
                )
            elif message.animation:
                await client.send_animation(
                    chat_id=target_chat.id, 
                    animation=file_path, 
                    caption=text if text else message.caption, 
                    caption_entities=entities
                )
            elif message.document:
                await client.send_document(
                    chat_id=target_chat.id, 
                    document=file_path, 
                    caption=text if text else message.caption, 
                    caption_entities=entities
                )
            elif message.audio:
                await client.send_audio(
                    chat_id=target_chat.id, 
                    audio=file_path, 
                    caption=text if text else message.caption, 
                    caption_entities=entities
                )
            elif message.voice:
                await client.send_voice(
                    chat_id=target_chat.id, 
                    voice=file_path, 
                    caption=text if text else message.caption, 
                    caption_entities=entities
                )
            elif message.video_note:
                await client.send_video_note(
                    chat_id=target_chat.id, 
                    video_note=file_path
                )
            else:
                await client.send_document(
                    chat_id=target_chat.id, 
                    document=file_path, 
                    caption=text if text else message.caption
                )
                
        # 3. अगर सिर्फ सादा टेक्स्ट मैसेज है
        elif text:
            await client.send_message(
                chat_id=target_chat.id,
                text=text,
                entities=entities
            )
        else:
            # किसी भी अन्य बचे हुए मैसेज के लिए डायरेक्ट कॉपी मेथड
            await client.copy_message(
                chat_id=target_chat.id,
                from_chat_id=message.chat.id,
                message_id=message.id
            )
            
    except Exception as e:
        print(f"Error aagya bhai: {e}")
        
    finally:
        # स्टोरेज भरने से बचाने के लिए डाउनलोड की गई फाइल को तुरंत डिलीट करना
        if file_path and os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass

while True:
    try:
        print("Advanced Bot is running 24/7 non-stop with full media & sticker support...")
        app.run()
    except Exception as e:
        print(f"Connection lost, restarting in 5 seconds... Error: {e}")
        time.sleep(5)
