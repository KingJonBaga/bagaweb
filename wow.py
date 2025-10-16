from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/menu')
def menu():
    return render_template('menu.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/order', methods=['GET', 'POST'])
def order():
    if request.method == 'POST':
        flavor = request.form['flavor']
        qty = int(request.form['qty'])
        name = request.form['name']
        phone = request.form['phone']
        price = float(request.form['price'])
        total = price * qty

        return f"""
        <h2>Thank you, {name}! 💕</h2>
        <p>Your order for <strong>{qty} × {flavor}</strong> has been received.</p>
        <p>Total: <strong>₱{total:.2f}</strong></p>
        <p>We’ll contact you soon at {phone}!</p>
        <a href='/menu'>← Back to Menu</a>
        """

    flavor = request.args.get('flavor', '')
    price = request.args.get('price', '')
    return render_template('order.html', flavor=flavor, price=price)


if __name__ == '__main__':
    app.run(debug=True)
