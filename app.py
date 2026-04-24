import os
from flask import Flask
from flask_restful import Api
from flask_cors import CORS
from dotenv import load_dotenv
from extensions import db, migrate, ma
from api.empleados import EmpleadoListResource, EmpleadoResource

# Cargar variables de entorno del archivo .env
load_dotenv()

app = Flask(__name__)
CORS(app) # Habilitar CORS para integración con Frontend

# Configuración de la base de datos MySQL
user = os.getenv('DB_USER')
pw = os.getenv('DB_PASSWORD')
host = os.getenv('DB_HOST')
port = os.getenv('DB_PORT')
db_name = os.getenv('DB_NAME')

app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{user}:{pw}@{host}:{port}/{db_name}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar las extensiones
db.init_app(app)
migrate.init_app(app, db)
ma.init_app(app)

# Configurar Flask-RESTful
api = Api(app)

@app.route('/')
def home():
    """Ruta raíz para verificar que el servidor funciona."""
    return {
        "mensaje": "¡Bienvenido a la API de Recursos Humanos!",
        "estado": "Servidor funcionando correctamente",
        "ruta_empleados": "/empleados"
    }, 200

# Registro de rutas (endpoints)
api.add_resource(EmpleadoListResource, '/empleados')
api.add_resource(EmpleadoResource, '/empleados/<int:id>')

if __name__ == '__main__':
    # Ejecutar la aplicación
    app.run(debug=True)
