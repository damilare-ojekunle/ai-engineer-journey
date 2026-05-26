# Guessing Game done and completed

# What to build:

# 1. Computer picks random number 1-100

# 2. Player guesses; computer says "higher" or "lower"

# 3. Track number of attempts

# 4. Show score (attempts) at end

# 5. Let player play again without restarting

# 6. Keep a high score list (using a list)

# Contact Book CLI Manager

# Features:

# 1. Add contact (name, phone, email)

# 2. View all contacts (formatted as table)

# 3. Search by name (case-insensitive)

# 4. Delete contact

# 5. Update contact

# 6. Save to file (optional – uses Ch 8, but you can start without it)

# Data structure example:

# contacts = [

# {"name": "Alice", "phone": "555-1234", "email": "alice@example.com"},

# ...

# ]

# Rules for strong password:

# - At least 8 characters

# - Contains uppercase, lowercase, digit, special character

# - No common words (check against a list)

#

# Return: score (1-5) and reasons for improvement

#

# Example usage:

# check_password("Hello123!") → "Strong password (score 5)"

# check_password("password") → "Weak: too common, no uppercase, no digit"

# Menu:

# 1. View items (product name, price, stock)

# 2. Add item to cart (by product code)

# 3. Remove item from cart

# 4. View cart (item, quantity, subtotal)

# 5. Checkout (calculate total + tax, apply discount code)

#

# Products stored as dictionary of dictionaries:

# products = {

# "A001": {"name": "Apple", "price": 0.50, "stock": 50},

# "A002": {"name": "Banana", "price": 0.30, "stock": 100},

# }

# Cart: list of (product_code, quantity)

# Create a "Choose Your Own Adventure" with:

# - Multiple rooms (dictionary mapping)

# - Inventory (list)

# - Player stats (dictionary)

# - Enemies (random encounters)

# - Commands: go north/south/east/west, take item, use item, fight, quit

#

# Example room structure:

# rooms = {

# "entrance": {

# "description": "You are at the castle entrance. Doors to north and east.",

# "north": "hall",

# "east": "kitchen",

# "items": ["torch"]

# },

# ...

# }
