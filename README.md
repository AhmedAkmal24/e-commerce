# ModernShop - Premium Ecommerce Store

A modern, responsive ecommerce store built with Flask, Bootstrap 5, and beautiful animations.

## Features

- 🎨 **Modern UI/UX** - Beautiful gradient design with glass morphism effects
- 📱 **Fully Responsive** - Works perfectly on all devices
- ✨ **Smooth Animations** - AOS (Animate On Scroll) library integration
- 🛒 **Shopping Cart** - Add, remove, and manage cart items
- 👤 **User Authentication** - Registration and login system
- 🔍 **Product Search** - Search and filter products by category
- 🎯 **Product Details** - Detailed product pages with image zoom
- 💳 **Checkout Process** - Streamlined checkout experience
- 🔒 **Secure** - Password hashing and session management

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Database**: SQLite
- **Animations**: AOS (Animate On Scroll)
- **Icons**: Font Awesome
- **Images**: Unsplash API

## Installation

1. **Clone or download the project**
   ```bash
   cd "ecommerce store"
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

## Usage

### Getting Started
1. Visit the homepage to browse featured products
2. Create an account or login to start shopping
3. Browse products by category or use the search function
4. Add items to your cart and proceed to checkout

### Demo Accounts
You can create a new account or use these demo credentials:
- **Username**: demo
- **Password**: demo123

### Sample Data
The application comes pre-loaded with sample products including:
- Electronics (headphones, smartphones, smartwatches)
- Fashion items (shoes, sunglasses)
- Home & Living (mugs, desk lamps)
- Accessories (backpacks)

## Project Structure

```
ecommerce store/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── ecommerce.db          # SQLite database (created automatically)
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Homepage
│   ├── products.html     # Products listing
│   ├── product_detail.html # Individual product page
│   ├── cart.html         # Shopping cart
│   ├── login.html        # Login page
│   └── register.html     # Registration page
└── README.md             # This file
```

## Features Overview

### Homepage
- Hero section with call-to-action
- Featured product categories
- Product showcase with animations
- Newsletter subscription
- Feature highlights (shipping, security, returns)

### Products Page
- Category filtering
- Search functionality
- Product grid with hover effects
- Responsive design
- Load more functionality

### Product Detail Page
- High-quality product images with zoom
- Detailed product information
- Customer reviews
- Related products
- Add to cart functionality

### Shopping Cart
- Real-time quantity updates
- Price calculations
- Shipping information
- Promo code support
- Secure checkout process

### User Authentication
- User registration with validation
- Password strength checking
- Secure login system
- Session management

## Customization

### Colors and Styling
The application uses CSS custom properties for easy theming:

```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --accent-color: #f093fb;
    --success-color: #2ecc71;
    --danger-color: #e74c3c;
}
```

### Adding Products
Products are stored in SQLite database. You can:
1. Add products through the database directly
2. Modify the sample data in `app.py`
3. Create an admin interface (future enhancement)

### Database Schema
- **users**: User accounts and authentication
- **products**: Product catalog with details
- **cart**: Shopping cart items
- **orders**: Order history

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge

## Security Features

- Password hashing with Werkzeug
- SQL injection prevention
- Session-based authentication
- CSRF protection ready
- Secure cookie handling

## Performance

- Optimized images from Unsplash
- CDN-hosted libraries (Bootstrap, Font Awesome)
- Efficient database queries
- Lazy loading for animations

## Future Enhancements

- Payment gateway integration
- Order tracking
- Product reviews and ratings
- Wishlist functionality
- Admin dashboard
- Email notifications
- Social media integration
- Multi-language support

## Development

### Adding New Features
1. Create new routes in `app.py`
2. Add corresponding templates
3. Update navigation in `base.html`
4. Test thoroughly

### Database Migrations
The database is automatically created on first run. For schema changes:
1. Modify the `init_db()` function
2. Delete `ecommerce.db`
3. Restart the application

## Troubleshooting

### Common Issues

1. **Port already in use**
   - Change the port in `app.py`: `app.run(debug=True, port=5001)`

2. **Database errors**
   - Delete `ecommerce.db` and restart the application

3. **Missing dependencies**
   - Run `pip install -r requirements.txt`

4. **Template not found**
   - Ensure all templates are in the `templates/` directory

## License

This project is open source and available under the MIT License.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

For questions or issues, please create an issue in the repository or contact the development team.

---

**ModernShop** - Where modern design meets seamless shopping experience! 🛍️✨
