from datetime import datetime, timezone

from sqlalchemy import DateTime, String, ForeignKey, Text 
from sqlalchemy.orm import Mapped, mapped_column  # define columns 

from app.database import Base  # inherit the base class in database.py

class Prediction(Base):
    __tablename__ = "predictions"
    id : Mapped[int] = mapped_column(primary_key = True, index = True)  # id: col name, Mapped[int]: type 
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index = True)
    studytime: Mapped[int]
    failures: Mapped[int]
    absences: Mapped[int]
    g1: Mapped[int]
    g2: Mapped[int]
    predicted_g3: Mapped[float]
    risk_level: Mapped[str] = mapped_column(String(20))  # Max text 20 characters
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default = lambda: datetime.now(timezone.utc)  # small lambda function to save the accurate time of row 
    )

class Advice(Base):
    __tablename__ = "advice"
    id: Mapped[int] = mapped_column(primary_key = True, index = True)
    prediction_id: Mapped[int] = mapped_column(
        ForeignKey ("predictions.id"), unique = True, index = True
    )
    text: Mapped[str] = mapped_column(Text) 
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default = lambda: datetime.now(timezone.utc)
    )

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key = True, index = True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique = True, index = True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20), default = "student")
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default = lambda: datetime.now(timezone.utc)
    )