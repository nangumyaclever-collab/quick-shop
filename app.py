from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Quick Shop</title></head>
<body style="font-family:sans-serif;background:#f5f5f5;padding:15px;text-align:center">
<h1>🛍️ Quick Shop</h1>
<p>Tap order, we deliver in Kampala</p>

<div style="background:white;padding:15px;margin:10px;border-radius:15px">
<h3>Rolex - UGX 5,000</h3>
<a href="https://wa.me/2567XXXXXXXX?text=Hello,%20I%20want%20Rolex%20UGX%205000">
<button style="background:#25D366;color:white;padding:12px 30px;border:none;border-radius:10px;font-size:16px">Order on WhatsApp</button></a>
</div>

<div style="background:white;padding:15px;margin:10px;border-radius:15px">
<h3>Chicken Pilau - UGX 12,000</h3>
<a href="https://wa.me/2567XXXXXXXX?text=Hello,%20I%20want%20Chicken%20Pilau%20UGX%2012000">
<button style="background:#25D366;color:white;padding:12px 30px;border:none;border-radius:10px;font-size:16px">Order on WhatsApp</button></a>
</div>

<div style="background:white;padding:15px;margin:10px;border-radius:15px">
<h3>Fresh Juice - UGX 4,000</h3>
<a href="https://wa.me/2567XXXXXXXX?text=Hello,%20I%20want%20Fresh%20Juice%20UGX%204000">
<button style="background:#25D366;color:white;padding:12px 30px;border:none;border-radius:10px;font-size:16px">Order on WhatsApp</button></a>
</div>
</body></html>
'''

if __name__ == '__main__':
    app.run()
