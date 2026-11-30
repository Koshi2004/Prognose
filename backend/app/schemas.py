from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict, EmailStr  # used to validate data

# define how the student data should be 
class PredictRequest(BaseModel):
    studytime: int = Field(..., ge = 1, le = 4, description = "Weekly study time (1 = <2h, 2 = 2-5h, 3 = 5-10h, 4 = >10h)")  # ge = 1 means greater than or equal to one and le = 1 means less than or equal
    failures: int = Field(..., ge = 0, le = 3, description = "Past class failures (3 means 3 or more)")
    absences: int = Field(..., ge=0, le=93, description="Number of school absences")
    G1: int = Field(..., ge=0, le=20, description="First period grade")
    G2: int = Field(..., ge=0, le=20, description="Second period grade")

class PredictResponse(BaseModel):
    id: int 
    predicted_g3: float
    risk_level: str

class AdviceResponse(BaseModel):
    prediction_id: int
    advice: str
    cached: bool 

class PredictionRecord(BaseModel):
    model_config = ConfigDict(from_attributes = True)  # db read the objects and change it as JSON 

    id: int
    studytime: int
    failures: int
    absences: int
    g1: int
    g2: int
    predicted_g3: float
    risk_level: str
    created_at: datetime

class UserCreate(BaseModel):
    name: str = Field(..., min_length = 1,max_length = 100)
    email: EmailStr
    password: str = Field(..., min_length = 8, max_length = 128)

class UserPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    role: str
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"