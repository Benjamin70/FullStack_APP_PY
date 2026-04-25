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
    
    # Forzamos que el ID siempre se llame idEmpleado en el JSON
    idEmpleado = fields.Integer(attribute="idEmpleado", dump_only=True, data_key="idEmpleado")
    # Forzamos que el sueldo sea Float para evitar errores de serialización Decimal
    sueldo = fields.Float()
