from pydantic import BaseModel, Field  # used to validate data

# define how the student data should be 
class PredictRequest(BaseModel):
    studytime: int = Field(..., ge = 1, le = 4, description = "Weekly study time (1 = <2h, 2 = 2-5h, 3 = 5-10h, 4 = >10h)")  # ge = 1 means greater than or equal to one and le = 1 means less than or equal
    failures: int = Field(..., ge = 0, le = 3, description = "Past class failures (3 means 3 or more)")
    absences: int = Field(..., ge=0, le=93, description="Number of school absences")
    G1: int = Field(..., ge=0, le=20, description="First period grade")
    G2: int = Field(..., ge=0, le=20, description="Second period grade")

class PredictResponse(BaseModel):
    predicted_g3: float
    risk_level: str