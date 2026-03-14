
# Aqui le decimos a python que use Flask pa' hacer la API
from flask import Flask, request, jsonify

# Esta vaina crea la aplicacion
app = Flask(__name__)

# RUTA 1: GET /saludo
# Solo pa' ver que la API esta prendida y caminando
@app.route('/saludo', methods=['GET'])
def saludo():
    # Devuelve un mensajito de que todo esta bien
    return jsonify({"mensaje": "API de Calculadora funcionando"})

# RUTA 2: GET /cuadrado/<numero>
# Recibe un numero en la URL y devuelve su cuadrado
# Ejemplo: /cuadrado/4  ->  resultado: 16
@app.route('/cuadrado/<int:numero>', methods=['GET'])
def cuadrado(numero):
    # Multiplicamos el numero por el mismo
    resultado = numero * numero
    # Devolvemos el numero original y el resultado
    return jsonify({"numero": numero, "resultado": resultado})

# RUTA 3: POST /operacion
# Recibe dos numeros y la operacion que se quiere hacer
# Operaciones: suma, resta, multiplicacion, division

@app.route('/operacion', methods=['POST'])
def operacion():
    # Agarramos los datos que mandaron en el JSON
    datos = request.json

    # Sacamos los dos numeros y la operacion del JSON
    a = datos.get('a')
    b = datos.get('b')
    op = datos.get('operacion')

    # Revisamos cual operacion pidieron y la hacemos
    if op == 'suma':
        resultado = a + b

    elif op == 'resta':
        resultado = a - b

    elif op == 'multiplicacion':
        resultado = a * b

    elif op == 'division':
        # Ojo aqui! No se puede dividir entre cero
        if b == 0:
            return jsonify({"error": "No se puede dividir entre cero mae"}), 400
        resultado = a / b

    else:
        # Si mandaron una operacion que no existe, avisamos
        return jsonify({"error": "Operacion invalida, use: suma, resta, multiplicacion o division"}), 400

    # Todo salio bien, devolvemos el resultado
    return jsonify({"a": a, "b": b, "operacion": op, "resultado": resultado})

# Aqui es donde arranca todo cuando corres el archivo
if __name__ == '__main__':
    app.run(debug=True)
