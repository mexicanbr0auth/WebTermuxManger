from flask import Flask 
import subprocess
from flask_cors import CORS

from flask.json import jsonify

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return app.send_static_file('index.html')

@app.route('/installed', methods=["GET"])
def installed():
    cmd = subprocess.run(['pkg', 'list-installed'], capture_output=True,  text=True)
    return jsonify({"resultado": cmd.stdout})
  
@app.route('/install/<package>', methods=["POST"])
def install(package):
    cmd = subprocess.run(['pkg', 'install', f'{package}', '-y'], capture_output=True, text=True)
    if cmd.returncode == 0:
        return jsonify({
            "mensagem": f"O pacote '{package}' foi instalado com sucesso!",
            "detalhes": cmd.stdout
        })
    else:
        return jsonify({
            "erro": f"Não foi possível instalar o pacote '{package}'.",
            "detalhes_do_erro": cmd.stderr
        }), 400
@app.route('/delete/<package>', methods=["POST"])
def delete(package):
    cmd = subprocess.run(['pkg', 'remove', f'{package}', '-y'], capture_output=True, text=True)
    if cmd.returncode == 0:
        return jsonify({
            "menssagem": f"O Pacote '{package}' Foi Deletado",
            "detalhes": cmd.stdout
        })
    else:
        return jsonify({
            "erro": f"Nao Foi Possivel Deletar O Pacote '{package}' ",
            "detalhes": cmd.stdout 
        })


class PkgApi:
    def run(self):
        app.run(debug=True)
