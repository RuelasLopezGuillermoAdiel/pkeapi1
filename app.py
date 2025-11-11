from flask import Flask, render, templates, redirect, url_for, flash
import requests

app = Flask(__name__)
app.secret_key= 'tu_clave_secreta_aqui'
API = "https://pokeapi.co/api/v2/pokemon/"
@app.route("/")
def index():
    return render_templates('index.html')

@app.route('/search', methods=['POST'])
def search_pokemon():
    pokemon_name = request.form.get('pokemon_name', '').strip().lower()
    
    if not pokemon_name:
        flash('Porfavor, ingresa un nombre de un pokemon', 'Error')
        return redirect(url_for('index'))

try: 
    resp = requests.get(f"{API}{pokemon_name}")
    if resp.status_code == 200:
        pokemon_data =resp.json()
        return render_template('oikemon.html', pokemon)

if __name__ == '__name__':
    app.run(debug=True)