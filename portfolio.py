from flask import Flask, request
from datetime import datetime
import random

app = Flask(__name__)

# --- Dynamic Content ---
skills = [
    "Python Developer 🐍", "Web Developer 🌐", "Java Programmer ☕",
    "C Programmer ⚙️", "Frontend Designer 🎨"
]

projects = [
    ("AI Study Group – Acadumate", "HTML, CSS, JS"),
    ("Grillix Smart Recipe App", "HTML, JS"),
    ("To-Do List App", "JavaScript"),
    ("Responsive Navbar", "Bootstrap"),
    ("REST API with Flask", "Python")
]

quotes = [
    "Code is like humor. When you have to explain it, it’s bad.",
    "First, solve the problem. Then write the code.",
    "Make it work, make it right, make it fast.",
    "Talk is cheap. Show me the code."
]

# ---------------------------------------------------
# HOME PAGE
# ---------------------------------------------------
@app.route("/")
def home():
    today = datetime.now().strftime("%A, %d %B %Y")
    highlighted_skill = random.choice(skills)
    quote = random.choice(quotes)

    html = f"""
    <html>
    <head>
        <title>My Portfolio</title>

        <style>
            body {{
                font-family: 'Poppins', sans-serif;
                background: linear-gradient(135deg, #2A2A72, #009FFD);
                color: white;
                text-align: center;
                padding: 40px;
            }}

            h1 {{
                font-size: 45px;
                margin-bottom: 10px;
                animation: fadeIn 1s ease-in-out;
            }}

            p {{
                font-size: 20px;
            }}

            .box {{
                background: rgba(255,255,255,0.1);
                margin: 20px auto;
                padding: 20px;
                width: 70%;
                border-radius: 15px;
                backdrop-filter: blur(10px);
                animation: slideUp 0.8s ease-in-out;
            }}

            ul {{
                list-style: none;
                padding: 0;
            }}
            li {{
                margin: 8px;
                font-size: 18px;
            }}

            a {{
                display: inline-block;
                margin-top: 20px;
                padding: 12px 25px;
                background: #fff;
                color: #000;
                border-radius: 25px;
                text-decoration: none;
                font-weight: bold;
                transition: 0.3s;
            }}

            a:hover {{
                background: gold;
                transform: scale(1.05);
            }}

            @keyframes fadeIn {{
                from {{ opacity: 0; transform: scale(0.8); }}
                to {{ opacity: 1; transform: scale(1); }}
            }}

            @keyframes slideUp {{
                from {{ opacity: 0; transform: translateY(20px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
        </style>
    </head>

    <body>
        <h1>Hi, I'm Poornima 👋</h1>
        <p><b>{today}</b></p>
        <p><i>"{quote}"</i></p>

        <div class="box">
            <h2>🔥 Highlighted Skill</h2>
            <p style="font-size:24px; font-weight:bold;">{highlighted_skill}</p>
        </div>

        <div class="box">
            <h2>🛠 My Skills</h2>
            <ul>
                {''.join(f"<li>{s}</li>" for s in skills)}
            </ul>
        </div>

        <div class="box">
            <h2>📌 Projects</h2>
            <ul>
                {''.join(f"<li><b>{p[0]}</b> — {p[1]}</li>" for p in projects)}
            </ul>
        </div>

        <a href="/contact">Contact Me</a>
    </body>
    </html>
    """
    return html


# ---------------------------------------------------
# CONTACT PAGE
# ---------------------------------------------------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        msg_list = [
            f"Thank you, {name}! Your message was received ❤️",
            f"Got it, {name}! I’ll contact you soon 😊",
            f"Thanks {name}, your message means a lot 🚀"
        ]
        return random.choice(msg_list)

    html = """
    <html>
    <head>
        <title>Contact Me</title>
        <style>
            body {
                font-family: Poppins, sans-serif;
                background: #121212;
                color: white;
                text-align: center;
                padding: 50px;
            }
            form {
                background: #1f1f1f;
                width: 60%;
                margin: auto;
                padding: 20px;
                border-radius: 20px;
            }
            input, textarea {
                width: 80%;
                padding: 10px;
                margin: 10px;
                border-radius: 10px;
                border: none;
            }
            button {
                padding: 12px 25px;
                background: gold;
                border: none;
                border-radius: 25px;
                font-weight: bold;
            }
            a { color: gold; text-decoration: none; }
        </style>
    </head>

    <body>
        <h1>📩 Contact Me</h1>

        <form method="POST">
            <input type="text" name="name" placeholder="Your Name" required><br>
            <input type="email" name="email" placeholder="Your Email" required><br>
            <textarea name="message" placeholder="Your Message" rows="4" required></textarea><br>
            <button type="submit">Send Message</button>
        </form>

        <br><a href="/">← Back to Home</a>
    </body>
    </html>
    """
    return html


# ---------------------------------------------------
# CUSTOM 404 ERROR PAGE
# ---------------------------------------------------
@app.errorhandler(404)
def not_found(e):
    return "<h1 style='text-align:center;margin-top:50px;'>404 - Page Not Found ❌</h1>", 404


# ---------------------------------------------------
# RUN APP
# ---------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, request
from datetime import datetime
import random

app = Flask(__name__)

# --- Dynamic Content ---
skills = [
    "Python Developer 🐍", "Web Developer 🌐", "Java Programmer ☕",
    "C Programmer ⚙️", "Frontend Designer 🎨"
]

projects = [
    ("AI Study Group – Acadumate", "HTML, CSS, JS"),
    ("Grillix Smart Recipe App", "HTML, JS"),
    ("To-Do List App", "JavaScript"),
    ("Responsive Navbar", "Bootstrap"),
    ("REST API with Flask", "Python")
]

quotes = [
    "Code is like humor. When you have to explain it, it’s bad.",
    "First, solve the problem. Then write the code.",
    "Make it work, make it right, make it fast.",
    "Talk is cheap. Show me the code."
]

# ---------------------------------------------------
# HOME PAGE
# ---------------------------------------------------
@app.route("/")
def home():
    today = datetime.now().strftime("%A, %d %B %Y")
    highlighted_skill = random.choice(skills)
    quote = random.choice(quotes)

    html = f"""
    <html>
    <head>
        <title>My Portfolio</title>

        <style>
            body {{
                font-family: 'Poppins', sans-serif;
                background: linear-gradient(135deg, #2A2A72, #009FFD);
                color: white;
                text-align: center;
                padding: 40px;
            }}

            h1 {{
                font-size: 45px;
                margin-bottom: 10px;
                animation: fadeIn 1s ease-in-out;
            }}

            p {{
                font-size: 20px;
            }}

            .box {{
                background: rgba(255,255,255,0.1);
                margin: 20px auto;
                padding: 20px;
                width: 70%;
                border-radius: 15px;
                backdrop-filter: blur(10px);
                animation: slideUp 0.8s ease-in-out;
            }}

            ul {{
                list-style: none;
                padding: 0;
            }}
            li {{
                margin: 8px;
                font-size: 18px;
            }}

            a {{
                display: inline-block;
                margin-top: 20px;
                padding: 12px 25px;
                background: #fff;
                color: #000;
                border-radius: 25px;
                text-decoration: none;
                font-weight: bold;
                transition: 0.3s;
            }}

            a:hover {{
                background: gold;
                transform: scale(1.05);
            }}

            @keyframes fadeIn {{
                from {{ opacity: 0; transform: scale(0.8); }}
                to {{ opacity: 1; transform: scale(1); }}
            }}

            @keyframes slideUp {{
                from {{ opacity: 0; transform: translateY(20px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
        </style>
    </head>

    <body>
        <h1>Hi, I'm Poornima 👋</h1>
        <p><b>{today}</b></p>
        <p><i>"{quote}"</i></p>

        <div class="box">
            <h2>🔥 Highlighted Skill</h2>
            <p style="font-size:24px; font-weight:bold;">{highlighted_skill}</p>
        </div>

        <div class="box">
            <h2>🛠 My Skills</h2>
            <ul>
                {''.join(f"<li>{s}</li>" for s in skills)}
            </ul>
        </div>

        <div class="box">
            <h2>📌 Projects</h2>
            <ul>
                {''.join(f"<li><b>{p[0]}</b> — {p[1]}</li>" for p in projects)}
            </ul>
        </div>

        <a href="/contact">Contact Me</a>
    </body>
    </html>
    """
    return html


# ---------------------------------------------------
# CONTACT PAGE
# ---------------------------------------------------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        msg_list = [
            f"Thank you, {name}! Your message was received ❤️",
            f"Got it, {name}! I’ll contact you soon 😊",
            f"Thanks {name}, your message means a lot 🚀"
        ]
        return random.choice(msg_list)

    html = """
    <html>
    <head>
        <title>Contact Me</title>
        <style>
            body {
                font-family: Poppins, sans-serif;
                background: #121212;
                color: white;
                text-align: center;
                padding: 50px;
            }
            form {
                background: #1f1f1f;
                width: 60%;
                margin: auto;
                padding: 20px;
                border-radius: 20px;
            }
            input, textarea {
                width: 80%;
                padding: 10px;
                margin: 10px;
                border-radius: 10px;
                border: none;
            }
            button {
                padding: 12px 25px;
                background: gold;
                border: none;
                border-radius: 25px;
                font-weight: bold;
            }
            a { color: gold; text-decoration: none; }
        </style>
    </head>

    <body>
        <h1>📩 Contact Me</h1>

        <form method="POST">
            <input type="text" name="name" placeholder="Your Name" required><br>
            <input type="email" name="email" placeholder="Your Email" required><br>
            <textarea name="message" placeholder="Your Message" rows="4" required></textarea><br>
            <button type="submit">Send Message</button>
        </form>

        <br><a href="/">← Back to Home</a>
    </body>
    </html>
    """
    return html


# ---------------------------------------------------
# CUSTOM 404 ERROR PAGE
# ---------------------------------------------------
@app.errorhandler(404)
def not_found(e):
    return "<h1 style='text-align:center;margin-top:50px;'>404 - Page Not Found ❌</h1>", 404


# ---------------------------------------------------
# RUN APP
# ---------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, request
from datetime import datetime
import random

app = Flask(__name__)

# --- Dynamic Content ---
skills = [
    "Python Developer 🐍", "Web Developer 🌐", "Java Programmer ☕",
    "C Programmer ⚙️", "Frontend Designer 🎨"
]

projects = [
    ("AI Study Group – Acadumate", "HTML, CSS, JS"),
    ("Grillix Smart Recipe App", "HTML, JS"),
    ("To-Do List App", "JavaScript"),
    ("Responsive Navbar", "Bootstrap"),
    ("REST API with Flask", "Python")
]

quotes = [
    "Code is like humor. When you have to explain it, it’s bad.",
    "First, solve the problem. Then write the code.",
    "Make it work, make it right, make it fast.",
    "Talk is cheap. Show me the code."
]

# ---------------------------------------------------
# HOME PAGE
# ---------------------------------------------------
@app.route("/")
def home():
    today = datetime.now().strftime("%A, %d %B %Y")
    highlighted_skill = random.choice(skills)
    quote = random.choice(quotes)

    html = f"""
    <html>
    <head>
        <title>My Portfolio</title>

        <style>
            body {{
                font-family: 'Poppins', sans-serif;
                background: linear-gradient(135deg, #2A2A72, #009FFD);
                color: white;
                text-align: center;
                padding: 40px;
            }}

            h1 {{
                font-size: 45px;
                margin-bottom: 10px;
                animation: fadeIn 1s ease-in-out;
            }}

            p {{
                font-size: 20px;
            }}

            .box {{
                background: rgba(255,255,255,0.1);
                margin: 20px auto;
                padding: 20px;
                width: 70%;
                border-radius: 15px;
                backdrop-filter: blur(10px);
                animation: slideUp 0.8s ease-in-out;
            }}

            ul {{
                list-style: none;
                padding: 0;
            }}
            li {{
                margin: 8px;
                font-size: 18px;
            }}

            a {{
                display: inline-block;
                margin-top: 20px;
                padding: 12px 25px;
                background: #fff;
                color: #000;
                border-radius: 25px;
                text-decoration: none;
                font-weight: bold;
                transition: 0.3s;
            }}

            a:hover {{
                background: gold;
                transform: scale(1.05);
            }}

            @keyframes fadeIn {{
                from {{ opacity: 0; transform: scale(0.8); }}
                to {{ opacity: 1; transform: scale(1); }}
            }}

            @keyframes slideUp {{
                from {{ opacity: 0; transform: translateY(20px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
        </style>
    </head>

    <body>
        <h1>Hi, I'm Poornima 👋</h1>
        <p><b>{today}</b></p>
        <p><i>"{quote}"</i></p>

        <div class="box">
            <h2>🔥 Highlighted Skill</h2>
            <p style="font-size:24px; font-weight:bold;">{highlighted_skill}</p>
        </div>

        <div class="box">
            <h2>🛠 My Skills</h2>
            <ul>
                {''.join(f"<li>{s}</li>" for s in skills)}
            </ul>
        </div>

        <div class="box">
            <h2>📌 Projects</h2>
            <ul>
                {''.join(f"<li><b>{p[0]}</b> — {p[1]}</li>" for p in projects)}
            </ul>
        </div>

        <a href="/contact">Contact Me</a>
    </body>
    </html>
    """
    return html


# ---------------------------------------------------
# CONTACT PAGE
# ---------------------------------------------------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        msg_list = [
            f"Thank you, {name}! Your message was received ❤️",
            f"Got it, {name}! I’ll contact you soon 😊",
            f"Thanks {name}, your message means a lot 🚀"
        ]
        return random.choice(msg_list)

    html = """
    <html>
    <head>
        <title>Contact Me</title>
        <style>
            body {
                font-family: Poppins, sans-serif;
                background: #121212;
                color: white;
                text-align: center;
                padding: 50px;
            }
            form {
                background: #1f1f1f;
                width: 60%;
                margin: auto;
                padding: 20px;
                border-radius: 20px;
            }
            input, textarea {
                width: 80%;
                padding: 10px;
                margin: 10px;
                border-radius: 10px;
                border: none;
            }
            button {
                padding: 12px 25px;
                background: gold;
                border: none;
                border-radius: 25px;
                font-weight: bold;
            }
            a { color: gold; text-decoration: none; }
        </style>
    </head>

    <body>
        <h1>📩 Contact Me</h1>

        <form method="POST">
            <input type="text" name="name" placeholder="Your Name" required><br>
            <input type="email" name="email" placeholder="Your Email" required><br>
            <textarea name="message" placeholder="Your Message" rows="4" required></textarea><br>
            <button type="submit">Send Message</button>
        </form>

        <br><a href="/">← Back to Home</a>
    </body>
    </html>
    """
    return html


# ---------------------------------------------------
# CUSTOM 404 ERROR PAGE
# ---------------------------------------------------
@app.errorhandler(404)
def not_found(e):
    return "<h1 style='text-align:center;margin-top:50px;'>404 - Page Not Found ❌</h1>", 404


# ---------------------------------------------------
# RUN APP
# ---------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)