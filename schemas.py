from extensions import ma
from models import Empleado

class EmpleadoSchema(ma.SQLAlchemyAutoSchema):
    """
    Schema para serializar y deserializar objetos Empleado.
    SQLAlchemyAutoSchema genera automáticamente los campos basados en el modelo.
    """
    class Meta:
        model = Empleado
        load_instance = True # Permite que .load() devuelva una instancia del modelo
