from extensions import db

class Empleado(db.Model):
    """
    Representa la tabla 'empleado' en la base de datos.
    """
    __tablename__ = 'empleado'
    
    # Mapeo de columnas solicitado
    id_empleado = db.Column('idEmpleado', db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=False)
    departamento = db.Column(db.String(100), nullable=False)
    sueldo = db.Column(db.Numeric(10, 2), nullable=False)

    def __repr__(self):
        return f'<Empleado {self.nombre}>'
