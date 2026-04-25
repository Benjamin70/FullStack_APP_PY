import os
from flask import Flask
from flask_restful import Api
from flask_cors import CORS
from dotenv import load_dotenv
from extensions import db, migrate, ma
from api.empleados import EmpleadoListResource, EmpleadoResource

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)
# Configuración de CORS total para evitar bloqueos en desarrollo
CORS(app, resources={r"/api/*": {"origins": "*"}}) 

# Configuración de la base de datos
user = os.getenv('DB_USER')
pw = os.getenv('DB_PASSWORD')
host = os.getenv('DB_HOST')
port = os.getenv('DB_PORT')
db_name = os.getenv('DB_NAME')

app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{user}:{pw}@{host}:{port}/{db_name}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar extensiones
db.init_app(app)
migrate.init_app(app, db)
ma.init_app(app)

# Configurar Flask-RESTful con prefijo /api
api = Api(app, prefix='/api')

@app.route('/')
def home():
    return {
        "mensaje": "Servidor RRHH Academy - Online",
        "api_v1": "/api/empleados"
    }, 200

# Registro de rutas (endpoints)
api.add_resource(EmpleadoListResource, '/empleados')
api.add_resource(EmpleadoResource, '/empleados/<int:id>')

if __name__ == '__main__':
    # Puerto 8080 solicitado para el frontend
    app.run(port=8080, debug=True)
