from flask import request
from flask_restful import Resource
from extensions import db
from models import Empleado
from schemas import EmpleadoSchema

# Instanciamos los esquemas para uso en los métodos
empleado_schema = EmpleadoSchema()
empleados_schema = EmpleadoSchema(many=True)

class EmpleadoListResource(Resource):
    """
    Controlador para la ruta /empleados
    """
    def get(self):
        """Lista todos los empleados (Read)"""
        empleados = Empleado.query.all()
        return empleados_schema.dump(empleados), 200

    def post(self):
        """Crea un nuevo empleado (Create)"""
        data = request.get_json()
        try:
            nuevo_empleado = empleado_schema.load(data)
            db.session.add(nuevo_empleado)
            db.session.commit()
            return empleado_schema.dump(nuevo_empleado), 201
        except Exception as e:
            return {"error": str(e)}, 400

class EmpleadoResource(Resource):
    """
    Controlador para rutas individuales /empleados/<id>
    """
    def get(self, id):
        """Obtiene un empleado por su ID (Read individual)"""
        empleado = Empleado.query.get_or_404(id)
        return empleado_schema.dump(empleado), 200

    def put(self, id):
        """Actualiza un empleado (Update)"""
        empleado = Empleado.query.get_or_404(id)
        data = request.get_json()
        
        empleado.nombre = data.get('nombre', empleado.nombre)
        empleado.departamento = data.get('departamento', empleado.departamento)
        empleado.sueldo = data.get('sueldo', empleado.sueldo)
        
        db.session.commit()
        return empleado_schema.dump(empleado), 200

    def delete(self, id):
        """Elimina un empleado (Delete)"""
        empleado = Empleado.query.get_or_404(id)
        db.session.delete(empleado)
        db.session.commit()
        return '', 204
