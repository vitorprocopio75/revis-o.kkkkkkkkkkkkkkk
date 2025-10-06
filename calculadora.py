from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/soma')
def soma():
    try:
        valor1 = float(request.args.get("valor1"))
        valor2 = float(request.args.get("valor2"))
        resultado = valor1 + valor2
        return {"resultado": resultado}
    except (TypeError, ValueError):
        return {"erro": "Parâmetros inválidos. Use números."}

@app.route('/subtrair')
def subtrair():
    try:
        valor1 = float(request.args.get("valor1"))
        valor2 = float(request.args.get("valor2"))
        resultado = valor1 - valor2
        return {"resultado": resultado}
    except (TypeError, ValueError):
        return {"erro": "Parâmetros inválidos. Use números."}

@app.route('/multiplicar')
def multiplicar():
    try:
        valor1 = float(request.args.get("valor1"))
        valor2 = float(request.args.get("valor2"))
        resultado = valor1 * valor2
        return {"resultado": resultado}
    except (TypeError, ValueError):
        return {"erro": "Parâmetros inválidos. Use números."}

@app.route('/dividir')
def dividir():
    try:
        valor1 = float(request.args.get("valor1"))
        valor2 = float(request.args.get("valor2"))
        
        if valor2 == 0:
            return {"erro": "Divisão por zero não é permitida"}
        
        resultado = valor1 / valor2
        return {"resultado": resultado}
    except (TypeError, ValueError):
        return {"erro": "Parâmetros inválidos. Use números."}

if __name__ == '__main__':
    app.run(debug=True)