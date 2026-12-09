

from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/mensaje", methods=["POST"])
def recibir_mensaje():
    datos = request.get_json() or {}

    correo = datos.get("correo", "")
    contrasena = datos.get("contrasena", "")

    print("CORREO RECIBIDO:", correo)
    print("CONTRASEÑA RECIBIDA:", contrasena)
    print("FORMULARIO RECIBIDO CORRECTAMENTE")

    return jsonify({
        "respuesta": "Formulario recibido correctamente"
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
