from datetime import datetime, timezone

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column  # define columns 

from app.database import Base  # inherit the base class in database.py

class Prediction(Base):
    __tablename__ = "predictions"
    id : Mapped[int] = mapped_column(primary_key = True, index = True)  # id: col name, Mapped[int]: type 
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
