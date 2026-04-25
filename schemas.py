from extensions import ma
from models import Empleado
from marshmallow import fields

class EmpleadoSchema(ma.SQLAlchemyAutoSchema):
    """
    Esquema final profesional con mapeo explícito de campos.
    """
    class Meta:
        model = Empleado
        load_instance = True
    
    # Aseguramos que el nombre del campo sea idEmpleado para Angular
    idEmpleado = fields.Integer(attribute="idEmpleado", dump_only=True, data_key="idEmpleado")
    sueldo = fields.Float()
