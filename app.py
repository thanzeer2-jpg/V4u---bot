
from flask import Flask, request
app = Flask(__name__)

# AI BOT LOGIC
def ai_reply(msg):
    msg = msg.lower()
    if "hi" in msg or "hello" in msg:
        return "🏠 *Welcome to V4U Real Estate Kollam!* 🏠\n\nI'm Thanzeer AI Assistant!\n\nWe have:\n1️⃣ Houses for Sale\n2️⃣ Lands\n3️⃣ Flats\n\nTell me:\n- Your Budget?\n- Location? (Kollam/Kottarakkara/Anchal)\n\nOr Call: 7902883723"
    elif "house" in msg:
        return "🏡 *Houses Available:*\n\n1. 3BHK Kottarakkara - 4 Cent - ₹42L\n2. 2BHK Kollam Town - ₹35L\n\nSend *BUDGET* and *LOCATION* - I will send details!\n\n📞 Call Thanzeer: 7902883723"
    elif "land" in msg:
        return "🌳 *Lands Available:*\n\n1. 10 Cent Anchal Road - ₹6L/Cent\n2. 5 Cent Kottarakkara - ₹8L/Cent\n\nSend your location preference!\n📞 7902883723"
    elif "budget" in msg or "lakh" in msg or "lakhs" in msg:
        return "💰 Great! What's your budget?\n\nEx: 30 lakhs, 50 lakhs\n\nAnd location?\nKollam / Kottarakkara / Karunagapally?\n\nI will find best property for you!\n📞 7902883723 - Thanzeer"
    else:
        return f"Thanks for your message: '{msg}'\n\n🏠 *V4U Real Estate Kollam* is here to help!\n\nOur expert Thanzeer will reply soon!\n\n📞 For URGENT: Call 7902883723\n🌐 Website: https://v4u-bot.onrender.com\n\nPlease send:\n- Budget\n- Location"

HTML = """
<!DOCTYPE html><html><head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>V4U Real Estate AI - 7902883723</title>
<style>
body{font-family:Arial;margin:0;background:#f0f2f5}
.header{background:#0a192f;color:#fff;padding:20px;text-align:center}
.header h1{color:#ffcc00;margin:0}
.banner{background:#000;color:#fff;padding:40px 15px;text-align:center}
.card{background:#fff;margin:15px;border-radius:15px;overflow:hidden;box-shadow:0 4px 15px rgba(0,0,0,0.1)}
.card img{width:100%;height:200px;object-fit:cover}
.card-body{padding:15px}
.price{color:green;font-weight:bold;font-size:22px}
.btn{background:#25D366;color:#fff;padding:12px 25px;border-radius:30px;text-decoration:none;display:inline-block;font-weight:bold}
.btn2{background:#0a192f;margin-left:8px}
#chat{position:fixed;bottom:20px;right:15px;width:320px;background:#fff;border-radius:15px;box-shadow:0 5px 25px rgba(0,0,0,0.3);display:none;z-index:9999}
#chat-head{background:#25D366;color:#fff;padding:15px;border-radius:15px 15px 0 0;font-weight:bold}
#msgs{height:250px;overflow-y:auto;padding:15px;background:#e5ddd5}
.msg{background:#fff;padding:8px 12px;border-radius:10px;margin:5px 0;max-width:80%}
.msg.ai{background:#dcf8c6;margin-left:auto}
.chat-input{display:flex;padding:10px}
.chat-input input{flex:1;padding:10px;border-radius:20px;border:1px solid #ccc}
.chat-input button{background:#25D366;border:none;color:#fff;padding:10px 15px;border-radius:20px;margin-left:5px}
.chat-btn{position:fixed;bottom:20px;right:20px;background:#25D366;color:#fff;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:30px;box-shadow:0 4px 15px rgba(0,0,0,0.3);cursor:pointer;z-index:9998}
</style>
<script>
function toggleChat(){
 var c=document.getElementById('chat');
 c.style.display=c.style.display=='block'?'none':'block';
}
function sendMsg(){
 var i=document.getElementById('input'); var t=i.value; if(!t)return;
 var m=document.getElementById('msgs');
 m.innerHTML+='<div class="msg">'+t+'</div>';
 fetch('/ai?msg='+encodeURIComponent(t)).then(r=>r.text()).then(d=>{
   m.innerHTML+='<div class="msg ai">'+d.replace(/\\n/g,'<br>')+'</div>';
   m.scrollTop=m.scrollHeight;
 });
 i.value=''; m.scrollTop=m.scrollHeight;
}
</script>
</head><body>
<div class="header"><h1>V4U REAL ESTATE + AI BOT</h1><p>🏠 Kollam | 📞 7902883723 | 🤖 AI Online</p></div>
<div class="banner"><h2>Find Dream Property with AI Assistant</h2>
<a class="btn" href="https://wa.me/917902883723?text=Hi%20Thanzeer%20AI">WhatsApp: 7902883723</a>
<p style="margin-top:10px">Or Chat with AI Bot Right Here ↓</p></div>

<div class="card"><img src="https://images.unsplash.com/photo-1570129477492-45c003edd2be">
<div class="card-body"><h3>3BHK House - Kottarakkara - 4 Cent</h3><p>📍 Near KSRTC</p><p class="price">₹42 Lakhs</p>
<a class="btn" href="https://wa.me/917902883723?text=I%20want%203BHK%20Kottarakkara">WhatsApp</a><a class="btn btn2" href="tel:+917902883723">Call</a></div></div>

<div class="card"><img src="https://images.unsplash.com/photo-1500382017468-9049fed747ef">
<div class="card-body"><h3>Land - 10 Cent - Main Road</h3><p>📍 Anchal Road</p><p class="price">₹6L / Cent</p>
<a class="btn" href="https://wa.me/917902883723?text=I%20want%20Land%20Kollam">WhatsApp</a><a class="btn btn2" href="tel:+917902883723">Call</a></div></div>

<div class="chat-btn" onclick="toggleChat()">💬</div>
<div id="chat">
<div id="chat-head">🤖 V4U AI Assistant - Online <span style="float:right;cursor:pointer" onclick="toggleChat()">X</span></div>
<div id="msgs"><div class="msg ai">Hi! 👋 I'm V4U AI Bot!<br>How can I help? Type:<br>• House<br>• Land<br>• Your Budget</div></div>
<div class="chat-input"><input id="input" placeholder="Type message..." onkeypress="if(event.key==='Enter')sendMsg()"><button onclick="sendMsg()">Send</button></div>
</div>

<div style="text-align:center;padding:20px"><h3>Thanzeer - 7902883723</h3><p>🤖 AI Bot + Human Support</p><p style="color:#888">v4u-bot.onrender.com - AI LIVE</p></div>
</body></html>
"""

@app.route("/")
def home(): return HTML

@app.route("/ai")
def ai():
    user_msg = request.args.get("msg", "hi")
    return ai_reply(user_msg)

@app.route("/webhook", methods=["GET","POST"])
def webhook():
    # For future WhatsApp Business API
    if request.method == "GET":
        return request.args.get("hub.challenge", "V4U AI OK")
    data = request.json
    return "OK"

if __name__ == "__main__": app.run()
