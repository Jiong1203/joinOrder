"""
LINE Bot 訊息處理器
"""
from flask import request, jsonify, current_app
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, FollowEvent
from app.line_bot import line_bot_bp
from config import Config

# 初始化 LINE Bot API
line_bot_api = LineBotApi(Config.LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(Config.LINE_CHANNEL_SECRET)


@line_bot_bp.route('/callback', methods=['POST'])
def callback():
    """LINE Webhook 回調處理"""
    # 取得 X-Line-Signature header
    signature = request.headers.get('X-Line-Signature')
    
    if not signature:
        return jsonify({'error': 'Missing signature'}), 400
    
    # 取得請求內容
    body = request.get_data(as_text=True)
    
    try:
        # 驗證簽章並處理事件
        handler.handle(body, signature)
    except InvalidSignatureError:
        return jsonify({'error': 'Invalid signature'}), 400
    except Exception as e:
        current_app.logger.error(f'LINE Bot error: {str(e)}')
        return jsonify({'error': 'Internal error'}), 500
    
    return jsonify({'status': 'OK'}), 200


@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    """處理文字訊息"""
    user_id = event.source.user_id
    message_text = event.message.text
    
    # TODO: 實作訊息處理邏輯
    # 例如：關鍵字指令（查名單、報名等）
    
    reply_text = f'收到訊息：{message_text}\n（功能開發中）'
    
    line_bot_api.reply_message(
        event.reply_token,
        TextMessage(text=reply_text)
    )


@handler.add(FollowEvent)
def handle_follow(event):
    """處理加入好友事件"""
    user_id = event.source.user_id
    
    # TODO: 建立使用者記錄
    
    line_bot_api.reply_message(
        event.reply_token,
        TextMessage(text='歡迎使用運動揪團 BOT！')
    )

