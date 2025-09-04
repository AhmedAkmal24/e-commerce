from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Database initialization
def init_db():
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            image_url TEXT,
            category TEXT,
            stock INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Cart table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cart (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            product_id INTEGER,
            quantity INTEGER DEFAULT 1,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')
    
    # Orders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            total_amount REAL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Insert sample products
    cursor.execute('SELECT COUNT(*) FROM products')
    if cursor.fetchone()[0] == 0:
        sample_products = [
            ('Wireless Bluetooth Headphones', 'High-quality wireless headphones with noise cancellation', 99.99, 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=300', 'Electronics'),
            ('Smart Watch', 'Feature-rich smartwatch with health monitoring', 299.99, 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=300', 'Electronics'),
            ('Laptop Backpack', 'Durable laptop backpack with multiple compartments', 49.99, 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=300', 'Accessories'),
            ('Coffee Mug', 'Premium ceramic coffee mug with elegant design', 19.99, 'https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=300', 'Home'),
            ('Running Shoes', 'Comfortable running shoes for daily exercise', 79.99, 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=300', 'Fashion'),
            ('Smartphone', 'Latest smartphone with advanced camera features', 699.99, 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=300', 'Electronics'),
            ('Desk Lamp', 'Modern LED desk lamp with adjustable brightness', 39.99, 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300', 'Home'),
            ('Sunglasses', 'Stylish sunglasses with UV protection', 59.99, 'https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=300', 'Fashion')
        ]
        
        for product in sample_products:
            cursor.execute('''
                INSERT INTO products (name, description, price, image_url, category, stock)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (*product, 50))
    
    conn.commit()
    conn.close()

# Routes
@app.route('/')
def home():
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products LIMIT 8')
    products = cursor.fetchall()
    conn.close()
    return render_template('index.html', products=products)

@app.route('/products')
def products():
    category = request.args.get('category')
    search = request.args.get('search', '')
    
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    
    if category:
        cursor.execute('SELECT * FROM products WHERE category = ?', (category,))
    elif search:
        cursor.execute('SELECT * FROM products WHERE name LIKE ? OR description LIKE ?', 
                      (f'%{search}%', f'%{search}%'))
    else:
        cursor.execute('SELECT * FROM products')
    
    products = cursor.fetchall()
    conn.close()
    return render_template('products.html', products=products, category=category, search=search)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
    product = cursor.fetchone()
    conn.close()
    
    if not product:
        flash('Product not found', 'error')
        return redirect(url_for('products'))
    
    return render_template('product_detail.html', product=product)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('ecommerce.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if user and check_password_hash(user[3], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            flash('Login successful!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        conn = sqlite3.connect('ecommerce.db')
        cursor = conn.cursor()
        
        try:
            password_hash = generate_password_hash(password)
            cursor.execute('INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
                          (username, email, password_hash))
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists', 'error')
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('home'))

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    if 'user_id' not in session:
        flash('Please login to add items to cart', 'error')
        return redirect(url_for('login'))
    
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    
    # Check if item already in cart
    cursor.execute('SELECT * FROM cart WHERE user_id = ? AND product_id = ?', 
                  (session['user_id'], product_id))
    existing_item = cursor.fetchone()
    
    if existing_item:
        cursor.execute('UPDATE cart SET quantity = quantity + 1 WHERE user_id = ? AND product_id = ?',
                      (session['user_id'], product_id))
    else:
        cursor.execute('INSERT INTO cart (user_id, product_id, quantity) VALUES (?, ?, ?)',
                      (session['user_id'], product_id, 1))
    
    conn.commit()
    conn.close()
    flash('Item added to cart!', 'success')
    return redirect(request.referrer or url_for('products'))

@app.route('/cart')
def cart():
    if 'user_id' not in session:
        flash('Please login to view cart', 'error')
        return redirect(url_for('login'))
    
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT c.id, p.name, p.price, c.quantity, p.image_url, p.id
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    ''', (session['user_id'],))
    cart_items = cursor.fetchall()
    
    total = sum(item[2] * item[3] for item in cart_items)
    conn.close()
    
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/remove_from_cart/<int:cart_id>')
def remove_from_cart(cart_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM cart WHERE id = ? AND user_id = ?', 
                  (cart_id, session['user_id']))
    conn.commit()
    conn.close()
    
    flash('Item removed from cart', 'info')
    return redirect(url_for('cart'))

@app.route('/checkout')
def checkout():
    if 'user_id' not in session:
        flash('Please login to checkout', 'error')
        return redirect(url_for('login'))
    
    conn = sqlite3.connect('ecommerce.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT SUM(p.price * c.quantity)
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    ''', (session['user_id'],))
    total = cursor.fetchone()[0] or 0
    
    if total > 0:
        # Create order
        cursor.execute('INSERT INTO orders (user_id, total_amount) VALUES (?, ?)',
                      (session['user_id'], total))
        
        # Clear cart
        cursor.execute('DELETE FROM cart WHERE user_id = ?', (session['user_id'],))
        
        conn.commit()
        flash('Order placed successfully!', 'success')
    else:
        flash('Your cart is empty', 'error')
    
    conn.close()
    return redirect(url_for('home'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
