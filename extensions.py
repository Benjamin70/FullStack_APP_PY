from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_marshmallow import Marshmallow

# db: Maneja la conexión ORM
db = SQLAlchemy()
# migrate: Gestiona las versiones de la base de datos (Alembic)
migrate = Migrate()
# ma: Se encarga de convertir objetos Python a JSON (y viceversa)
ma = Marshmallow()
