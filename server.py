from conexion_sql import read_car, save_car
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/registrar")
def registrar():
    return render_template("registrar.html")

@app.route("/consultar")
def consultar():
    return render_template("consultar.html")

@app.route("/consultar_carro", methods= ["post"])
def consultar_carro():
    serie = request.form.get("serie")
    data = read_car (serie)
    return f"modelo: {data}"



@app.route("/registrar_carro", methods= ["post"])
def registrar_carro():
    modelo = request.form.get("modelo")
    serie = request.form.get("serie")
    marca = request.form.get("marca")
    color = request.form.get("color")
    valor = request.form.get("valor")
    save_car(modelo, serie, marca, color, valor)
    return f"<h1> Registro exitoso </h1>"


if __name__ == "__main__":
    print("Servidor iniciado")
    app.run(port=8000, debug=True)
