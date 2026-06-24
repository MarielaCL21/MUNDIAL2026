from flask import Flask, render_template, request
from collections import Counter
from datos.equipos import equipos
import random

from simulacion.mundial import jugar_torneo

app = Flask(__name__)

ultimos_resultados = {}
historial_simulaciones = []
ultimo_campeon = ""
ultimo_torneo = None


# ------------------------
# DASHBOARD
# ------------------------
@app.route('/')
def dashboard():
    return render_template('dashboard.html', campeon=ultimo_campeon)


# ------------------------
# SIMULACIÓN MONTECARLO
# ------------------------
@app.route("/simular", methods=["POST"])
def simular():

    global ultimos_resultados, ultimo_campeon, historial_simulaciones, ultimo_torneo

    iteraciones = int(request.form.get("iteraciones", 1000))
    sorpresa = int(request.form.get("sorpresa", 50))

    resultados = []

    for _ in range(iteraciones):
        equipos_list = list(equipos.keys())
        random.shuffle(equipos_list)

        campeon, _ = jugar_torneo(equipos_list, sorpresa)
        resultados.append(campeon)

    conteo = Counter(resultados)

    data = {
        equipo: round((veces / iteraciones) * 100, 2)
        for equipo, veces in conteo.most_common()
    }

    ultimos_resultados = data

    # campeón más probable
    ultimo_campeon = max(data, key=data.get)

    # torneo real para ver bracket coherente
    equipos_list = list(equipos.keys())
    random.shuffle(equipos_list)

    campeon_real, rondas_real = jugar_torneo(equipos_list, sorpresa)

    ultimo_torneo = {
        "campeon": campeon_real,
        "rondas": rondas_real
    }

    # historial top 10
    historial_simulaciones.append({
        "id": len(historial_simulaciones) + 1,
        "campeon": ultimo_campeon,
        "ranking": dict(list(data.items())[:10])
    })

    if len(historial_simulaciones) > 10:
        historial_simulaciones.pop(0)

    return render_template("resultados.html", resultados=data)


# ------------------------
# BRACKET (MISMO TORNEO REAL)
# ------------------------
@app.route('/bracket')
def bracket():

    equipos_list = list(equipos.keys())
    random.shuffle(equipos_list)

    campeon, rondas = jugar_torneo(equipos_list, 50)

    return render_template(
        "bracket.html",
        rondas=rondas,
        campeon=campeon
    )


# ------------------------
# HISTORIAL
# ------------------------
@app.route("/historial")
def historial():
    return render_template("historial.html",
                           historial=historial_simulaciones)


# ------------------------
# RESULTADOS
# ------------------------
@app.route('/resultados')
def resultados():
    return render_template('resultados.html', resultados=ultimos_resultados)


# ------------------------
# RANKING
# ------------------------
@app.route('/ranking')
def ranking():
    ordenados = sorted(equipos.items(), key=lambda x: x[1], reverse=True)
    return render_template('ranking.html', ranking=ordenados)


# ------------------------
# ESTADÍSTICAS
# ------------------------
@app.route("/estadisticas")
def estadisticas():

    if not historial_simulaciones:
        return render_template("estadisticas.html",
                               nombres=[],
                               valores=[],
                               historial=[])

    ult = historial_simulaciones[-1]

    ordenados = sorted(
        ult["ranking"].items(),
        key=lambda x: x[1],
        reverse=True
    )

    nombres = [e[0] for e in ordenados]
    valores = [e[1] for e in ordenados]

    return render_template(
        "estadisticas.html",
        nombres=nombres,
        valores=valores,
        historial=historial_simulaciones
    )


# ------------------------
# RUN
# ------------------------
if __name__ == "__main__":
    app.run(debug=True)