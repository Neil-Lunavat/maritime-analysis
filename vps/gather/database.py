from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Index, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'maritime.db')
DATABASE_URL = f"sqlite:///{DB_PATH}"

Base = declarative_base()

class Ship(Base):
    __tablename__ = 'ships'
    
    ship_id = Column(String, primary_key=True)
    shipname = Column(String)
    shiptype = Column(Integer)
    length = Column(Integer)
    width = Column(Integer)
    dwt = Column(Float)
    flag = Column(String)
    gt_shiptype = Column(Integer)
    type_name = Column(String)
    last_updated = Column(DateTime, default=datetime.utcnow)

    positions = relationship("Position", back_populates="ship")

class Position(Base):
    __tablename__ = 'positions'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ship_id = Column(String, ForeignKey('ships.ship_id'), nullable=False)
    reported_at = Column(DateTime, nullable=False)
    lat = Column(Float, nullable=False)
    lon = Column(Float, nullable=False)
    speed = Column(Float)
    course = Column(Float)
    heading = Column(Float)
    rot = Column(Float)
    status_name = Column(String)
    
    ship = relationship("Ship", back_populates="positions")

Index('idx_position_ship_time', Position.ship_id, Position.reported_at)
Index('idx_position_reported_at', Position.reported_at)

def init_db():
    from sqlalchemy import create_engine
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(engine)
    return engine

def get_session(engine):
    Session = sessionmaker(bind=engine)
    return Session()
