from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ===== INTRO MAZMORRA =====
intro_texto = """Has despertado en una extraña mazmorra conocida como UPQ, una universidad llena de desafíos y pruebas.

Todo parece confuso, pero en tus manos llevas un pergamino: el reglamento. En él se encuentran las reglas necesarias para sobrevivir y avanzar en este mundo.

Si lo comprendes y lo sigues, podrás superar cada prueba que esta mazmorra te imponga."""

# ===== TEXTOS SECCIÓN =====
intros = {
    "reglas": "La Cámara de las Reglas: Normas de convivencia y asistencia.",
    "notas": "El Oráculo de las Notas: Evaluación y sanciones.",
    "skills": "Skills a desbloquear: Objetivos y comportamiento.",
    "tiempo": "La Línea del Tiempo: Fechas clave del semestre."
}

# ===== PREGUNTAS =====
preguntas = {

    "reglas": [
        {
            "texto": "Si un aprendiz llega al salón después de que la campana ha resonado y los diez minutos de gracia han expirado, ¿qué destino le aguarda según los códices del reglamento?",
            "opciones": [
                "Será expulsado del recinto sin posibilidad de aprendizaje.",
                "Podrá permanecer en la clase, mas su presencia no será registrada como asistencia.",
                "Se le contará la asistencia si promete no volver a tardar.",
                "Será marcado con falta grave y enviado con el tutor inmediatamente."
            ],
            "correcta": 1
        },
        {
            "texto": "Para que un discípulo sea digno de enfrentar las pruebas parciales del conocimiento, ¿qué porcentaje de asistencia debe haber cumplido en su travesía académica?",
            "opciones": [
                "50%, pues la mitad del camino basta para aprender.",
                "70%, si demuestra esfuerzo en clase.",
                "80%, como exige el reglamento para acceder a evaluación parcial.",
                "100%, sin excepción alguna."
            ],
            "correcta": 2
        }
    ],

    "notas": [
        {
            "texto": "Si un estudiante ha sido constante en su presencia, mas descuida las tareas que le son encomendadas, ¿qué castigo dicta el Oráculo sobre su derecho a ser evaluado?",
            "opciones": [
                "Podrá ser evaluado únicamente con su asistencia.",
                "Perderá el derecho a evaluación parcial al no cumplir el 80% de trabajos.",
                "Solo se le reducirá una pequeña parte de su calificación.",
                "Podrá entregar todo al final del semestre sin penalización."
            ],
            "correcta": 1
        },
        {
            "texto": "Si un discípulo osa copiar en las pruebas o entregar obras que no son de su autoría, ¿qué veredicto cae sobre él según las leyes del conocimiento?",
            "opciones": [
                "Recibe una advertencia sin consecuencias mayores.",
                "Solo se le reduce la calificación del trabajo.",
                "Es condenado a reprobar la asignatura y su falta es reportada.",
                "Puede repetir la prueba al día siguiente."
            ],
            "correcta": 2
        }
    ],

    "skills": [
        {
            "texto": "Si un aprendiz emplea artefactos mágicos como laptops o dispositivos sin autorización del maestro, ¿qué establece el reglamento?",
            "opciones": [
                "Puede utilizarlos libremente durante toda la clase.",
                "Su uso queda limitado exclusivamente a actividades indicadas por el docente.",
                "Solo están prohibidos durante los exámenes.",
                "Se permite su uso si el alumno termina antes sus tareas."
            ],
            "correcta": 1
        },
        {
            "texto": "¿Qué virtud se busca preservar al prohibir audífonos, alimentos y conductas indebidas dentro del aula?",
            "opciones": [
                "El silencio absoluto sin importar el aprendizaje.",
                "El orden, respeto y atención dentro del espacio educativo.",
                "Evitar que los alumnos socialicen entre ellos.",
                "Imponer reglas sin propósito pedagógico."
            ],
            "correcta": 1
        }
    ],

    "tiempo": [
        {
            "texto": "Si un alumno falta a su deber académico, ¿cuál es el plazo máximo que tiene para presentar su justificante ante las autoridades del saber?",
            "opciones": [
                "3 días después de la falta.",
                "Antes de finalizar el semestre.",
                "Dentro de las 24 horas posteriores mediante correo institucional del tutor.",
                "No existe límite de tiempo para justificar."
            ],
            "correcta": 2
        },
        {
            "texto": "Cuando llegue el día en que se revelan las calificaciones finales, ¿qué destino aguarda a los estudiantes según el reglamento?",
            "opciones": [
                "La asistencia es opcional y sin consecuencias.",
                "Todos deben presentarse para recibir retroalimentación y resultados.",
                "Solo los reprobados deben asistir.",
                "Las calificaciones se envían automáticamente sin necesidad de حضور."
            ],
            "correcta": 1
        }
    ]
}

# ===== RUTAS =====

@app.route("/")
def inicio():
    return render_template("index.html", texto=intro_texto)

@app.route("/juego")
def juego():
    return render_template("juego.html")

@app.route("/info/<seccion>")
def info(seccion):
    return render_template("info.html", texto=intros[seccion], seccion=seccion)

@app.route("/pregunta/<seccion>/<int:indice>")
def pregunta(seccion, indice):
    p = preguntas[seccion][indice]
    return render_template("pregunta.html", p=p, seccion=seccion, indice=indice)

@app.route("/respuesta", methods=["POST"])
def respuesta():
    seccion = request.form["seccion"]
    indice = int(request.form["indice"])
    opcion = int(request.form["opcion"])

    if opcion == preguntas[seccion][indice]["correcta"]:
        indice += 1
        if indice < len(preguntas[seccion]):
            return redirect(url_for("pregunta", seccion=seccion, indice=indice))
        else:
            return redirect(url_for("juego"))
    else:
        return redirect(url_for("pregunta", seccion=seccion, indice=indice))  # 👈 CORREGIDO

if __name__ == "__main__":
    app.run(debug=True, port=5001)