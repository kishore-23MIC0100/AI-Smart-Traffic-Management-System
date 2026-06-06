from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class TrafficData(Base):
    __tablename__ = "traffic_data"

    id = Column(Integer, primary_key=True)
    timestamp = Column(String)
    vehicle_count = Column(Integer)
    density = Column(String)
    signal_time = Column(Integer)

engine = create_engine("sqlite:///traffic.db")

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

print("Database connected successfully!")
