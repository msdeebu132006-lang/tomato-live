# Tomato Live

A food ordering system where users can login, browse menu, add to cart, apply coupon, spin and win, and place orders with live status tracking.

Live: https://tomato-live-uhzj.onrender.com

## Features
- User login with name and phone
- Menu with search and veg / non-veg filter
- Cart, coupon FIRST50, Spin and Win
- Place order with address and payment type
- Order status: PLACED, PREPARING, READY, DELIVERED, CANCELLED
- Admin dashboard with total orders and collection

## Tech Stack
- Frontend: HTML, CSS, JavaScript (index.html)
- Backend: Python (app.py)
- Database: SQLite
- Deployment: Render

## Architecture
User -> index.html -> Python API (/api/orders) -> SQLite database
Orders are saved in database, so they stay after restart.

## API
- POST /api/orders - create order
- GET /api/orders - list orders
- PATCH /api/orders/<id> - update status

## Run Locally
pip install -r requirements.txt
python app.py


## Test Login
No login required. Open the live link and place an order directly.

## Feature Status
Working: Menu, cart, order placement, order status, admin dashboard.
Not included: Online payment, user login.

## Screenshots
See the live app link above for the working app.

## AI Usage Log
Used Meta AI to help plan the app, write code, and fix deployment errors. I tested the app and checked the orders and dashboard myself.
