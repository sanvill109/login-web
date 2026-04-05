from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('main.html')

@app.route('/proses', methods=['POST'])
def proses():
    nama = request.form['nama']
    
    with open("data.txt", "a") as f:
        f.write(nama + "\n")
    
    return f"Halo, {nama}!"

app.run(debug=True)
