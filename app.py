from flask import Flask, render_template, request, redirect, url_for # type: ignore

app = Flask(__name__)

# --- TEMPORARY DATABASE ---
# Stores users in memory (resets when you stop the server)
users_db = {}

# large diamond packs data
large_pack_data = [
    {"diamonds": 55, "bonus": "50+5", "price": 75, "image": "img/Image 11.jpg"},
    {"diamonds": 86, "bonus": "78+8", "price": 115, "image": "img/Image 11.jpg"},
    {"diamonds": 110, "bonus": "100+10", "price": 146, "image": "img/Image 11.jpg"},
    {"diamonds": 257, "bonus": "234+23", "price": 330, "image": "img/Image 11.jpg"},
    {"diamonds": 706, "bonus": "625+81", "price": 892, "image": "img/Image 11.jpg"},
    {"diamonds": 2195, "bonus": "1860+335", "price": 2698, "image": "img/Image 11.jpg"},
]
# small diamond packs data
small_packs_data = [
    {"diamonds": 5, "bonus": "No Bonus", "price": 8, "image": "img/Image 10.jpg"},
    {"diamonds": 10, "bonus": "No Bonus", "price": 15, "image": "img/Image 10.jpg"},
    {"diamonds": 12, "bonus": "11+1", "price": 18, "image": "img/Image 10.jpg"},
    {"diamonds": 14, "bonus": "13+1", "price": 20, "image": "img/Image 10.jpg"},
    {"diamonds": 28, "bonus": "26+2", "price": 40, "image": "img/Image 10.jpg"},
    {"diamonds": 42, "bonus": "40+2", "price": 60, "image": "img/Image 10.jpg"},
]
# weekly pass data
weekly_pass_data = [
    {"name": "Weekly Pass (1x)", "desc": "7 Days Rewards", "price": 135, "image": "img/Image 11.jpg"},

    # Combos (Multipliers)
    {"name": "Weekly Pass (2x)", "desc": "14 Days Rewards", "price": 270, "image": "img/Image 11.jpg"},
    {"name": "Weekly Pass (3x)", "desc": "21 Days Rewards", "price": 405, "image": "img/Image 11.jpg"},
    {"name": "Weekly Pass (4x)", "desc": "28 Days Rewards", "price": 540, "image": "img/Image 11.jpg"},
    {"name": "Weekly Pass (5x)", "desc": "35 Days Rewards", "price": 675, "image": "img/Image 11.jpg"},

    # Special Pass
    {"name": "Twilight Pass", "desc": "Exclusive Permanent Skin", "price": 750, "image": "img/Image 13.jpg"},
]
# --- ROUTES ---

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Check if user exists and password matches
        if username in users_db and users_db[username] == password:
            return redirect(url_for('home'))
        else:
            error = "Invalid Username or Password!"

    return render_template('login.html', error=error)

@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if username in users_db:
            error = "User already exists!"
        elif password != confirm_password:
            error = "Passwords do not match!"
        else:
            users_db[username] = password
            print(f"User registered: {username}") # Shows in your terminal
            return redirect(url_for('login'))

    return render_template('registration.html', error=error)

@app.route('/large-pack')
def large_pack():
    return render_template('large_pack.html', packs=large_pack_data)

@app.route('/small-pack')
def small_pack():
    return render_template('small_pack.html', packs=small_packs_data)

@app.route('/weekly-pass')
def weekly_pass():
    return render_template('weekly.html', packs=weekly_pass_data)

if __name__ == '__main__':
    app.run(debug=True)
