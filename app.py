from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = 'hangman_secret'

# Default users - Updated to use your preferred profile name
users = {"admin": "123", "Anjali": "password"} 

# Expanded Technical Word Bank with Hints
technical_library = {
    "REACT": "A JavaScript library for building user interfaces.",
    "NODEJS": "An open-source, cross-platform JavaScript runtime environment.",
    "MONGODB": "A NoSQL database that uses JSON-like documents with optional schemas.",
    "EXPRESS": "A minimal and flexible Node.js web application framework.",
    "TYPESCRIPT": "A syntactic superset of JavaScript which adds static typing.",
    "DOCKER": "A platform for developing, shipping, and running applications in containers.",
    "KUBERNETES": "An open-source system for automating deployment and scaling of containerized apps.",
    "RECURSION": "A process in which a function calls itself as a subroutine.",
    "ALGORITHM": "A finite set of instructions used to solve a specific problem.",
    "FRONTEND": "The part of a website that users interact with directly.",
    "BACKEND": "The server-side of an application that handles logic and database tasks.",
    "FULLSTACK": "A developer who can work on both the client and server side of an application.",
    "API": "A set of protocols for building and integrating application software.",
    "GITHUB": "A platform for version control and collaboration using Git."
}

@app.route('/')
def home():
    if 'username' in session:
        if 'word' not in session:
            # Pick a random word and store its hint status
            word = random.choice(list(technical_library.keys())).upper()
            session['word'] = word
            session['attempts'] = 6
            session['guessed'] = []
            session['show_hint'] = False
        
        # Logic Fix: Ensure we compare letters as uppercase to avoid mismatch
        current_word = session.get('word', '').upper()
        guessed_list = session.get('guessed', [])
        
        display_word = [letter if letter in guessed_list else "_" for letter in current_word]
        
        # Determine if we should show the hint
        hint_text = technical_library.get(current_word) if session.get('show_hint') else None
        
        return render_template('index.html', 
                               username=session['username'], 
                               word=" ".join(display_word), 
                               attempts=session['attempts'],
                               hint=hint_text)
    return redirect(url_for('login'))

@app.route('/guess', methods=['POST'])
def guess():
    if 'username' not in session or session.get('attempts', 0) <= 0:
        return redirect(url_for('home'))

    letter = request.form.get('letter', '').upper()
    secret_word = session.get('word', '').upper()
    
    # Logic Fix: Re-assign the list to session to ensure Flask detects the change
    guessed_letters = session.get('guessed', [])
    
    if letter and letter not in guessed_letters:
        guessed_letters.append(letter)
        session['guessed'] = guessed_letters # Re-assignment triggers session save
        session.modified = True # Explicitly mark as modified
        
        if letter not in secret_word:
            session['attempts'] -= 1
            
    return redirect(url_for('home'))

@app.route('/reveal_hint')
def reveal_hint():
    """Allows user to see the hint at the cost of 2 attempts"""
    if 'username' in session and session.get('attempts', 0) > 2:
        session['show_hint'] = True
        session['attempts'] -= 2
    return redirect(url_for('home'))

@app.route('/new_game')
def new_game():
    session.pop('word', None)
    session.pop('attempts', None)
    session.pop('guessed', None)
    session.pop('show_hint', None)
    return redirect(url_for('home'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        u, p = request.form.get('username'), request.form.get('password')
        if u and p:
            users[u] = p
            return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        u, p = request.form.get('username'), request.form.get('password')
        if u in users and users[u] == p:
            # We don't clear() here to preserve user data if needed, 
            # but we set the username to start the session.
            session['username'] = u
            return redirect(url_for('home'))
        return render_template('login.html', error="Invalid Credentials")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)