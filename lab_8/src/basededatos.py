from sqlalchemy import Column, Float, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

# CONFIGURACIÓN INICIAL - DEBE ESTAR EN LA PARTE SUPERIOR
Base = declarative_base()


# MODELOS (ORM) - CLASES DEBEN ESTAR DEFINIDAS
class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), nullable=False)
    email = Column(String(50), unique=True)
    pedidos = relationship("Pedido", back_populates="cliente")


class Pedido(Base):
    __tablename__ = "pedidos"
    id = Column(Integer, primary_key=True)
    total = Column(Float, default=0.0)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    cliente = relationship("Usuario", back_populates="pedidos")
    items = relationship("ItemPedido", back_populates="pedido")


class ItemPedido(Base):
    __tablename__ = "items_pedido"
    id = Column(Integer, primary_key=True)
    producto = Column(String(100), nullable=False)
    precio = Column(Float, nullable=False)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
    pedido = relationship("Pedido", back_populates="items")


# CONEXIÓN A BASE DE DATOS
engine = create_engine("sqlite:///laboratorio8.db", echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# FUNCIÓN PARA OBTENER SESIÓN DE BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# PRUEBA PARA VERIFICAR QUE LAS CLASES EXISTEN
if __name__ == "__main__":
    print("=" * 50)
    print("VERIFICACIÓN DE basededatos.py")
    print("=" * 50)

    # Verifica que las clases existen
    try:
        print(f"✓ Base: {Base}")
        print(f"✓ Usuario: {Usuario}")
        print(f"✓ Pedido: {Pedido}")
        print(f"✓ ItemPedido: {ItemPedido}")
        print(f"✓ engine: {engine}")
        print(f"✓ SessionLocal: {SessionLocal}")
        print(f"✓ get_db: {get_db}")

        # Verifica atributos
        print(f"\n✓ Usuario.__tablename__: {Usuario.__tablename__}")
        print(f"✓ Pedido.__tablename__: {Pedido.__tablename__}")

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback

        traceback.print_exc()