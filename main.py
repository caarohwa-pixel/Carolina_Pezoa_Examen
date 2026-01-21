from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = ""
    edad = ""
    cantidad = ""
    total = 0
    descuento_monto = 0
    total_final = 0

    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        precio = 9000
        total = cantidad * precio

        if edad >= 18 and edad <= 30:
            descuento_monto = int(total * 0.15)
        elif edad > 30:
            descuento_monto = int(total * 0.25)

        total_final = total - descuento_monto

    return render_template(
        'ejercicio1.html',
        nombre=nombre,
        edad=edad,
        cantidad=cantidad,
        total=total,
        descuento_monto=descuento_monto,
        total_final=total_final
    )


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ""
    nombre = ""
    password = ""

    if request.method == 'POST':
        nombre = request.form['nombre']
        password = request.form['password']

        if nombre == 'juan' and password == 'admin':
            mensaje = 'Bienvenido administrador juan'
        elif nombre == 'pepe' and password == 'user':
            mensaje = 'Bienvenido usuario pepe'
        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template(
        'ejercicio2.html',
        mensaje=mensaje,
        nombre=nombre,
        password=password
    )


if __name__ == '__main__':
    app.run(debug=True)
