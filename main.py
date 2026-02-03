import requests
from flask import Flask, request

# 替换为你的Bot TOKEN（从@BotFather获取）
TOKEN = "你的Bot真实TOKEN"
# 替换为之前记录的Worker代理域名
PROXY_URL = "https://hidden-boat-2f3f.qq714041646.workers.dev/bot" + TOKEN

app = Flask(__name__)

@app.route('/' + TOKEN, methods=['POST'])
def webhook():
    update = request.get_json()
    chat_id = update['message']['chat']['id']
    text = update['message']['text']
    
    if text == '/start':
        response = "✅ Bot启动成功！"
        requests.post(f"{PROXY_URL}/sendMessage", json={"chat_id": chat_id, "text": response})
    
    return "OK"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
