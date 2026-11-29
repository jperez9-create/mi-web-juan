
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Videojuegos y su evolución</title>

        <style>
            body {
                margin: 0;
                font-family: Arial;
                background-color: #151515;
                color: white;
            }

            header {
                background-color: #5424a8;
                padding: 25px;
                text-align: center;
            }

            nav {
                background-color: #252525;
                padding: 15px;
                text-align: center;
            }

            nav a {
                color: white;
                text-decoration: none;
                margin: 15px;
            }

            section {
                padding: 25px;
                margin: 20px;
                background-color: #292929;
                border-radius: 10px;
            }

            h2 {
                color: #b78aff;
            }

            img {
                width: 100%;
                max-width: 500px;
                border-radius: 10px;
            }

            footer {
                background-color: #5424a8;
                text-align: center;
                padding: 15px;
            }
        </style>
    </head>

    <body>

        <header>
            <h1>VIDEOJUEGOS Y SU EVOLUCIÓN</h1>
            <p>Un recorrido por la historia y los avances tecnológicos</p>
        </header>

        <nav>
            <a href="#historia">Historia</a>
            <a href="#avances">Avances</a>
            <a href="#futuro">Futuro</a>
        </nav>

        <section id="historia">
            <h2>Historia de los videojuegos</h2>
            <p>
                Los videojuegos comenzaron a desarrollarse durante
                el siglo XX. Al principio tenían gráficos muy sencillos
                y pocas opciones de entretenimiento.
                Con el paso de los años fueron evolucionando hasta
                convertirse en una de las industrias más importantes
                del mundo.
            </p>
        </section>

        <section id="avances">
            <h2>Principales avances tecnológicos</h2>

            <h3>1. Gráficos y resolución</h3>
            <p>
                Los videojuegos pasaron de gráficos en 2D a mundos
                tridimensionales con detalles y movimientos más realistas.
            </p>

            <h3>2. Inteligencia artificial</h3>
            <p>
                Los personajes controlados por el computador ahora
                pueden reaccionar de manera más inteligente a las
                acciones de los jugadores.
            </p>

            <h3>3. Realidad virtual</h3>
            <p>
                Permite que los jugadores entren en mundos digitales
                mediante dispositivos especiales.
            </p>

            <h3>4. Juegos en línea</h3>
            <p>
                Ahora podemos jugar con personas de diferentes
                partes del mundo gracias a Internet.
            </p>
        </section>

        <section id="futuro">
            <h2>¿Qué esperamos del futuro?</h2>
            <p>
                En el futuro los videojuegos podrían tener gráficos
                todavía más realistas, inteligencia artificial avanzada,
                mundos más grandes y experiencias de realidad virtual
                mucho más completas.
            </p>
        </section>

        <footer>
            <p>Mi primera página web con Python y Flask</p>
            <p>2026 - Tecnología en Desarrollo de Software</p>
        </footer>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
