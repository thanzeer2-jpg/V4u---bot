
from flask import Flask
app = Flask(__name__)
HTML = """
<!DOCTYPE html><html><head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>V4U Real Estate Kollam 7902883723</title>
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
</style></head><body>
<div class="header"><h1>V4U REAL ESTATE</h1><p>🏠 Kollam | 📞 7902883723</p></div>
<div class="banner"><h2>Find Dream Property in Kollam</h2>
<a class="btn" href="https://wa.me/917902883723?text=Hi%20Thanzeer%20I%20want%20property%20in%20Kollam">WhatsApp: 7902883723</a></div>

<div class="card">
<img src="https://images.unsplash.com/photo-1570129477492-45c003edd2be">
<div class="card-body">
<h3>3BHK House - Kottarakkara - 4 Cent</h3><p>📍 Near KSRTC</p><p class="price">₹42 Lakhs</p>
<a class="btn" href="https://wa.me/917902883723?text=I%20want%203BHK%20Kottarakkara">WhatsApp</a>
<a class="btn btn2" href="tel:+917902883723">Call</a>
</div></div>

<div class="card">
<img src="https://images.unsplash.com/photo-1500382017468-9049fed747ef">
<div class="card-body">
<h3>Land - 10 Cent - Main Road</h3><p>📍 Anchal Road</p><p class="price">₹6L / Cent</p>
<a class="btn" href="https://wa.me/917902883723?text=I%20want%20Land%20Kollam">WhatsApp</a>
<a class="btn btn2" href="tel:+917902883723">Call</a>
</div></div>

<div class="card" style="text-align:center;background:#0a192f;color:#fff"><div class="card-body">
<h3>Sell Your Property FAST?</h3><p>5000+ Buyers in Kollam</p>
<a class="btn" href="https://wa.me/917902883723?text=I%20want%20to%20SELL%20property">Sell FREE</a>
</div></div>

<div style="text-align:center;padding:20px"><h3>Thanzeer - 7902883723</h3>
<a class="btn" style="background:#000" href="https://wa.me/917902883723">Chat Now</a>
<p style="color:#888">v4u-bot.onrender.com</p></div>
</body></html>
"""
@app.route("/")
def home(): return HTML
if __name__ == "__main__": app.run()
