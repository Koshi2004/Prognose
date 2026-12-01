import logging 

from fastapi.middleware.cors import CORSMiddleware

from contextlib import asynccontextmanager
from pathlib import Path  # Handle file path safely

import joblib  # Load the trained model
import pandas as pd 
from fastapi import FastAPI, Depends, HTTPException 
from sqlalchemy import select 
from sqlalchemy.orm import Session 

from app import models
from app.deps import get_current_user 
from app.routers import auth 
from app.database import Base, engine, get_db  
from app.schemas import (   # Use the rules already created 
    PredictRequest,
    PredictResponse, 
    PredictionRecord,
    AdviceResponse,
)    

from app.services.llm_service import generate_advice

logger = logging.getLogger(__name__)

# __file__ returns the current file
# .parent returns the folder "app"
MODEL_PATH = Path(__file__).parent / "ml" / "student_marks_model.joblib"
FEATURES = ["studytime", "failures", "absences", "G1", "G2"]  # same order as training

# Model Load
ml = {}

# lifespan : used to tell what will happen when the app start and stop
@asynccontextmanager 
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind = engine)  # Base.metadata: data of all tables , create_all: if there is no table create table , bind = engine : create in this db(prognose.db)
    ml["model"] = joblib.load(MODEL_PATH) # load once at startup 
    yield # app will run. before this line app will startup and after this shutdown
    ml.clear() # after app closed clean up that

# create app
app = FastAPI(title = "Prognose API", version = "0.1.0", lifespan = lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],  # all get,post are allowed 
    allow_headers=["*"], # all headers are allowed 
)
app.include_router(auth.router)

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
def predict(  # db: Session = Depends(get_db): tell db to run get_db and save the sessions in db
    data: PredictRequest, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    ):  
    row = pd.DataFrame([data.model_dump()])[FEATURES]
    pred = float(ml["model"].predict(row)[0])
    pred = min(max(pred, 0), 20)
    risk = get_risk_level(pred) 

    record = models.Prediction(
        user_id = current_user.id,
        studytime = data.studytime,
        failures = data.failures,
        absences = data.absences,
        g1 = data.G1,
        g2 = data.G2,
        predicted_g3 = round(pred, 1),
        risk_level = risk,
    )
    db.add(record)  # ready to save row
    db.commit()  # save db 
    db.refresh(record) 

    return PredictResponse(id = record.id, predicted_g3 = round(pred, 1), risk_level = risk)

@app.get("/predictions", response_model = list[PredictionRecord])
def list_predictions(
    limit: int = 20, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    ):
    # select(models.Prediction) = SELECT * FROM predictions
    # .order_by(models.Prediction.id.desc()) = ORDER BY id DESC
    # .limit(limit) = LIMIT 20
    stmt = (
        select(models.Prediction)
        .where(models.Prediction.user_id == current_user.id)
        .order_by(models.Prediction.id.desc())
        .limit(limit)
    )
    return db.scalars(stmt).all()  # run this query in db, all(): give all rows as a list 

@app.post("/advice/{prediction_id}", response_model=AdviceResponse)
def get_advice(
    prediction_id: int, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    ):
    prediction = db.get(models.Prediction, prediction_id)
    if prediction is None or prediction.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Prediction not found")

    existing = db.scalars(
        select(models.Advice).where(models.Advice.prediction_id == prediction_id)
    ).first()
    if existing:
        return AdviceResponse(prediction_id=prediction_id, advice=existing.text, cached=True)

    try:
        text = generate_advice(
            g1=prediction.g1,
            g2=prediction.g2,
            studytime=prediction.studytime,
            failures=prediction.failures,
            absences=prediction.absences,
            predicted_g3=prediction.predicted_g3,
            risk_level=prediction.risk_level,
        )
    except Exception:
        logger.exception("Gemini call failed")
        raise HTTPException(
            status_code=503,
            detail="AI advice is unavailable right now. Please try again later.",
        )

    if not text:
        raise HTTPException(status_code=503, detail="AI returned an empty answer. Please try again.")

    db.add(models.Advice(prediction_id=prediction_id, text=text))
    db.commit()
    return AdviceResponse(prediction_id=prediction_id, advice=text, cached=False)