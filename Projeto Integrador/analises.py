from datetime import datetime, timedelta
from dados import plantas

#Media do cafe.
def analisar_cafe(area, solo, clima, irrigacao, adubo, data_plantio):
    #A pontuacao comeca em zero.
    #Cada condicao boa soma 1 ponto; cada condicao ruim tira 1 ponto.
    pontos = 0

    #Puxa os dados do dados.py para a verificacao das regras do cafe.
    regras = plantas["cafe"]

    if area >= regras["area_minima"]:
        pontos += 1
    else:
        pontos -= 1

    if solo in regras["solos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if clima in regras["climas_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if irrigacao == regras["irrigacao_ideal"]:
        pontos += 1
    else:
        pontos -= 1

    if adubo in regras["adubos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    #Transforma a data do formulario em uma data que o Python consegue calcular.
    data_plantio = datetime.strptime(data_plantio, "%Y-%m-%d")

    #Soma a data de plantio com a media de dias ate a colheita do cafe.
    data_colheita = data_plantio + timedelta(days=regras["dias_colheita"])

    #Decide a resposta final usando a pontuacao.
    if pontos >= 3:
        resultado = "A plantacao de cafe tem boas chances de ficar boa."
    else:
        resultado = "A plantacao de cafe pode ter dificuldades."

    #Junta a mensagem da qualidade com a previsao de colheita.
    resultado += f" Previsao media de colheita: {data_colheita.strftime('%d/%m/%Y')}."

    return resultado

#Media da soja.
def analisar_soja(area, solo, clima, irrigacao, adubo, data_plantio):
    pontos = 0

    #Puxa os dados do dados.py para a verificacao das regras da soja.
    regras = plantas["soja"]

    if area >= regras["area_minima"]:
        pontos += 1
    else:
        pontos -= 1

    if solo in regras["solos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if clima in regras["climas_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if irrigacao == regras["irrigacao_ideal"]:
        pontos += 1
    else:
        pontos -= 1

    if adubo in regras["adubos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    data_plantio = datetime.strptime(data_plantio, "%Y-%m-%d")

    data_colheita = data_plantio + timedelta(days=regras["dias_colheita"])

    #Decide a resposta final usando a pontuacao.
    if pontos >= 3:
        resultado = "A plantacao de soja tem boas chances de ficar boa."
    else:
        resultado = "A plantacao de soja pode ter dificuldades."

    #Junta a mensagem da qualidade com a previsao de colheita.
    resultado += f" Previsao media de colheita: {data_colheita.strftime('%d/%m/%Y')}."

    return resultado

#Media do milho.
def analisar_milho(area, solo, clima, irrigacao, adubo, data_plantio):
    pontos = 0

    #Puxa os dados do dados.py para a verificacao das regras da milho.
    regras = plantas["milho"]

    if area >= regras["area_minima"]:
        pontos += 1
    else:
        pontos -= 1

    if solo in regras["solos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if clima in regras["climas_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if irrigacao == regras["irrigacao_ideal"]:
        pontos += 1
    else:
        pontos -= 1

    if adubo in regras["adubos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    data_plantio = datetime.strptime(data_plantio, "%Y-%m-%d")

    data_colheita = data_plantio + timedelta(days=regras["dias_colheita"])

    #Decide a resposta final usando a pontuacao.
    if pontos >= 3:
        resultado = "A plantacao de milho tem boas chances de ficar boa."
    else:
        resultado = "A plantacao de milho pode ter dificuldades."

    #Junta a mensagem da qualidade com a previsao de colheita.
    resultado += f" Previsao media de colheita: {data_colheita.strftime('%d/%m/%Y')}."

    return resultado

#Media da cana-de-acucar.
def analisar_canadeacucar(area, solo, clima, irrigacao, adubo, data_plantio):
    pontos = 0

    #Puxa os dados do dados.py para a verificacao das regras da cana-de-acucar.
    regras = plantas["cana-de-acucar"]

    if area >= regras["area_minima"]:
        pontos += 1
    else:
        pontos -= 1

    if solo in regras["solos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if clima in regras["climas_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if irrigacao == regras["irrigacao_ideal"]:
        pontos += 1
    else:
        pontos -= 1

    if adubo in regras["adubos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    data_plantio = datetime.strptime(data_plantio, "%Y-%m-%d")

    data_colheita = data_plantio + timedelta(days=regras["dias_colheita"])

    #Decide a resposta final usando a pontuacao.
    if pontos >= 3:
        resultado = "A plantacao de cana-de-acucar tem boas chances de ficar boa."
    else:
        resultado = "A plantacao de cana-de-acucar pode ter dificuldades."

    #Junta a mensagem da qualidade com a previsao de colheita.
    resultado += f" Previsao media de colheita: {data_colheita.strftime('%d/%m/%Y')}."

    return resultado

#Media da algodao.
def analisar_algodao(area, solo, clima, irrigacao, adubo, data_plantio):
    pontos = 0

    #Puxa os dados do dados.py para a verificacao das regras da algodao.
    regras = plantas["algodao"]

    if area >= regras["area_minima"]:
        pontos += 1
    else:
        pontos -= 1

    if solo in regras["solos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if clima in regras["climas_bons"]:
        pontos += 1
    else:
        pontos -= 1

    if irrigacao == regras["irrigacao_ideal"]:
        pontos += 1
    else:
        pontos -= 1

    if adubo in regras["adubos_bons"]:
        pontos += 1
    else:
        pontos -= 1

    data_plantio = datetime.strptime(data_plantio, "%Y-%m-%d")

    data_colheita = data_plantio + timedelta(days=regras["dias_colheita"])

    #Decide a resposta final usando a pontuacao.
    if pontos >= 3:
        resultado = "A plantacao de algodao tem boas chances de ficar boa."
    else:
        resultado = "A plantacao de algodao pode ter dificuldades."

    #Junta a mensagem da qualidade com a previsao de colheita.
    resultado += f" Previsao media de colheita: {data_colheita.strftime('%d/%m/%Y')}."

    return resultado