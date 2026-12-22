from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return '''
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Quick Shop</title></head>
<body style="font-family:sans-serif;background:linear-gradient(135deg,#FF8C00,#FFCC00,#25D366);background-attachment:fixed;padding:15px;text-align:center">
<h1>🛍️ Quick Shop</h1>
<p>Order, we deliver in Rukungiri</p>
<p>Made by Mr.programmer256</p>

<div style="background:white;padding:15px;margin:10px;border-radius:15px">
<h3>Rolex - UGX 7,000</h3>
<button onclick="pick('Rolex UGX 5000')" style="background:#25D366;color:white;padding:12px 30px;border:none;border-radius:10px;font-size:16px">Order Now</button>
</div>

<div style="background:white;padding:15px;margin:10px;border-radius:15px">
<h3>Chicken Pilau - UGX 59,000</h3>
<button onclick="pick('Chicken Pilau UGX 12000')" style="background:#25D366;color:white;padding:12px 30px;border:none;border-radius:10px;font-size:16px">Order Now</button>
</div>

<div style="background:white;padding:15px;margin:10px;border-radius:15px">
<h3>Fresh Juice - UGX 8,000</h3>
<button onclick="pick('Fresh Juice UGX 4000')" style="background:#25D366;color:white;padding:12px 30px;border:none;border-radius:10px;font-size:16px">Order Now</button>
</div>

<div id="form" style="display:none;background:white;padding:20px;margin:10px;border-radius:15px">
<h3 id="title">Your Order</h3>
<input id="phone" type="tel" placeholder="Your phone number" style="width:90%;padding:12px;margin:8px;border-radius:10px;border:1px solid #ccc;font-size:16px"><br>
<input id="loc" placeholder="Your location e.g. Wandegeya" style="width:90%;padding:12px;margin:8px;border-radius:10px;border:1px solid #ccc;font-size:16px"><br>
<input id="email" type="email" placeholder="Your email" style="width:90%;padding:12px;margin:8px;border-radius:10px;border:1px solid #ccc;font-size:16px"><br>
<button onclick="submitOrder()" style="background:#FF8C00;color:white;padding:14px 40px;border:none;border-radius:10px;font-size:17px;font-weight:bold">Submit Order</button>
</div>

<div style="background:white;padding:15px;margin:10px;border-radius:15px">
<h3>🟡 Pay MTN Mobile Money</h3>
<p>Send to: <b>0792954384</b><br>Name: MR.PROGRAMMER</p>
<a href="tel:*165*1%23"><button style="background:#FFCC00;color:black;padding:14px 30px;border:none;border-radius:10px;font-size:17px;font-weight:bold">Tap to Pay MTN</button></a>
<p style="font-size:14px">MTN will ask: number, amount, PIN</p>
</div>

<script>
let product='';
function pick(p){
 product=p;
 document.getElementById('title').textContent='Order: '+p;
 document.getElementById('form').style.display='block';
 document.getElementById('form').scrollIntoView({behavior:'smooth'});
}
function submitOrder(){
 let phone=document.getElementById('phone').value;
 let loc=document.getElementById('loc').value;
 let email=document.getElementById('email').value;
if(!phone||!loc||!email){alert('Enter phone, email and location');return;}
 let body='New Order%0AProduct: '+encodeURIComponent(product)+'%0APhone: '+encodeURIComponent(phone)+'%0AEmail: '+encodeURIComponent(email)+'%0ALocation: '+encodeURIComponent(loc);
 window.location.href='mailto:nangumyaclever@gmail.com?subject=New Quick Shop Order&body='+body;
}
</script>
</body></html>
'''
if __name__=='__main__':
    app.run()
