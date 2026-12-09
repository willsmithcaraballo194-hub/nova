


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

    print("Correo de prueba:", correo)
    print("Contraseña de prueba:", contrasena)

    return jsonify({
        "respuesta": "¡Bienvenido a NOVA!"
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
