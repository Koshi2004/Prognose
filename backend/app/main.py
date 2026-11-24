from contextlib import asynccontextmanager
from pathlib import Path  # Handle file path safely

import joblib  # Load the trained model
import pandas as pd 
from fastapi import FastAPI 

from app.schemas import PredictRequest, PredictResponse  # Use the rules already created 

# __file__ returns the current file
# .parent returns the folder "app"
MODEL_PATH = Path(__file__).parent / "ml" / "student_marks_model.joblib"
FEATURES = ["studytime", "failures", "absences", "G1", "G2"]  # same order as training

# Model Load
ml = {}

# lifespan : used to tell what will happen when the app start and stop
@asynccontextmanager 
async def lifespan(app: FastAPI):
    ml["model"] = joblib.load(MODEL_PATH) # load once at startup 
    yield # app will run. before this line app will startup and after this shutdown
    ml.clear() # after app closed clean up that

# create app
app = FastAPI(title = "Prognose API", version = "0.1.0", lifespan = lifespan)

# risk function
def get_risk_level(g3: float) -> str:
    if g3 >= 12:
        return "Safe"
    if g3 >= 10:
        return "Warning"
    return "At Risk"

# End Points
@app.get("/") # if a get request comes run the below lines
def health():
    return {
        "status": "ok",
        "app": "Prognose"
    }

# check whether the server is running or not
@app.post("/predict", response_model = PredictResponse)
def predict(data: PredictRequest):
    row = pd.DataFrame([data.model_dump()])[FEATURES]
    pred = float(ml["model"].predict(row)[0])
    pred = min(max(pred, 0), 20)
    return PredictResponse(predicted_g3 = round(pred, 1), risk_level = get_risk_level(pred))