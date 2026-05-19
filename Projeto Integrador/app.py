from flask import Flask, render_template, request
from analises import analisar_cafe, analisar_soja, analisar_milho, analisar_canadeacucar, analisar_algodao

#Flask fara a ligacao do Front com o Back.
#A logica das analises fica no arquivo analises.py.

#Cria a aplicação Web.
app = Flask(__name__)

#Cria a rota
@app.route('/')
def inicio():
    return render_template("index.html")

@app.route('/analisar', methods=['POST'])
def analisar():

    #Recebe os dados enviados pelo formulario do HTML.
    planta = request.form["planta"]
    area = float(request.form["area"])
    solo = request.form["solo"]
    clima = request.form["clima"]
    irrigacao = request.form["irrigacao"]
    adubo = request.form["adubo"]
    data_plantio = request.form["data_plantio"]

    resultado = ""

    #Chama a funcao do arquivo analises.py.
    if planta == "cafe":
        resultado = analisar_cafe(area, solo, clima, irrigacao, adubo, data_plantio)
    elif planta == "soja":
        resultado = analisar_soja(area, solo, clima, irrigacao, adubo, data_plantio)
    elif planta == "milho":
        resultado = analisar_milho(area, solo, clima, irrigacao, adubo, data_plantio)
    elif planta == "cana-de-acucar":
        resultado = analisar_canadeacucar(area, solo, clima, irrigacao, adubo, data_plantio)
    elif planta == "algodao":
        resultado = analisar_algodao(area, solo, clima, irrigacao, adubo, data_plantio)
    else:
        resultado = "Plantacao nao encontrada."

    # Retorna o texto final para aparecer no navegador.
    return resultado

#Inicia o Sistema
if __name__ == "__main__":
    app.run(debug=True)