from core.db import base
from sqlalchemy import Column, String, Integer, ForeignKey

class Admins(base):
    __tablename__ = 'admin'
    admin_id = Column( Integer, primary_key=True)
    admin_name = Column( String(30), nullable=False)
    admin_username = Column( String(30), unique=True, nullable=False)
    admin_password = Column( String(255), unique=True, nullable=False)