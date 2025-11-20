from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
 
class User(Base):
    __tablename__ = "users"
 
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
 
    services = relationship("Service", back_populates="owner")
 
 
class Service(Base):
    __tablename__ = "services"
 
    id = Column(Integer, primary_key=True)
    service_name = Column(String, nullable=False)
 
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="services")