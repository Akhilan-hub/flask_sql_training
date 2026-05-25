from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# 1. ஆப் ஸ்டார்ட் ஆகும்போது டேட்டாபேஸ் மற்றும் டேபிளை உருவாக்க ஒரு ஃபங்க்ஷன்
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # names அப்படின்னு ஒரு டேபிள் உருவாக்குறோம்
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS names (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# 2. மெயின் ஹோம் பேஜ் - இது டேட்டாபேஸ்ல இருக்குற பெயர்களை எடுத்து காட்டும்
@app.route('/')
def home():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # டேட்டாபேஸ்ல இருக்குற எல்லா பெயர்களையும் SELECT பண்றோம்
    cursor.execute("SELECT username FROM names")
    rows = cursor.fetchall() # எக்ஸாம்பிள்: [('Akhil',), ('Santhosh',)]
    
    conn.close()
    
    # இங்க பாருங்க, render_template வழியா அந்த பெயர்கள் லிஸ்ட்டை HTML-க்கு அனுப்புறோம்
    return render_template('index.html', all_names=rows)

# 3. பார்ம் சப்மிட் ஆகும்போது டேட்டாவை வாங்கி SQL-ல் INSERT பண்ணும் அட்ரஸ்
@app.route('/save', methods=['POST'])
def save_name():
    # HTML ஃபார்ம்ல இருந்து பயனர் டைப் பண்ண பேரை எடுக்குறோம்
    typed_name = request.form.get('username')
    
    if typed_name:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        
        # நீங்கள் எப்போதும் பயன்படுத்தும் அதே SQL INSERT குயரி!
        cursor.execute("INSERT INTO names (username) VALUES (?)", (typed_name,))
        
        conn.commit()
        conn.close()
        
    # டேட்டாபேஸ்ல சேவ் பண்ணிட்டு, பேஜை திரும்பவும் ஹோம் பக்கத்துக்கே திருப்பி விட்றோம் (Refresh மாதிரி)
    return redirect('/')

if __name__ == '__main__':
    init_db() # டேட்டாபேஸை ரெடி பண்ணுது
    app.run(debug=True)
