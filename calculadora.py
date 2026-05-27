import math
from flask import render_template, request

def calcular():

    num1 = float(request.form["num1"])
    operacao = request.form["operacao"]

    # RAIZ QUADRADA
    if operacao == "sqrt":

        if num1 < 0:
            return render_template(
                "calculadora.html",
                etapas="Não existe raiz de número negativo.",
                resultados="Erro"
            )

        resultado = math.sqrt(num1)

        return render_template(
            "calculadora.html",
            etapas=f"√{num1} = {resultado}",
            resultados=resultado
        )

    # LOGARITMO
    if operacao == "log":

        if num1 <= 0:
            return render_template(
                "calculadora.html",
                etapas="Logaritmo só existe para números positivos.",
                resultados="Erro"
            )

        resultado = math.log(num1)

        return render_template(
            "calculadora.html",
            etapas=f"log({num1}) = {resultado}",
            resultados=resultado
        )

    # PEGA O SEGUNDO NÚMERO
    num2 = float(request.form["num2"])

    # SOMA
    if operacao == "+":
        resultado = num1 + num2
        etapas = f"{num1} + {num2} = {resultado}"

    # SUBTRAÇÃO
    elif operacao == "-":
        resultado = num1 - num2
        etapas = f"{num1} - {num2} = {resultado}"

    # MULTIPLICAÇÃO
    elif operacao == "*":
        resultado = num1 * num2
        etapas = f"{num1} × {num2} = {resultado}"

    # DIVISÃO
    elif operacao == "/":

        if num2 == 0:
            return render_template(
                "calculadora.html",
                etapas="Não é possível dividir por zero.",
                resultados="Erro"
            )

        resultado = num1 / num2
        etapas = f"{num1} ÷ {num2} = {resultado}"

    # POTÊNCIA
    elif operacao == "**":
        resultado = num1 ** num2
        etapas = f"{num1} ^ {num2} = {resultado}"

    else:
        return render_template(
            "calculadora.html",
            etapas="Operação inválida.",
            resultados="Erro"
        )

    return render_template(
        "calculadora.html",
        etapas=etapas,
        resultados=resultado
    )