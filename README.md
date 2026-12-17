# 🎓 Prognose

> **Know the grade before it happens.**

Prognose is a full-stack web app that estimates a student's **final grade (G3)** from study habits and earlier exam scores, then gives **personalised AI study tips** to improve it.

It is an **estimate, not a verdict**: a prediction is a nudge to act early, not a label.

![status](https://img.shields.io/badge/status-learning%20project-blue)
![python](https://img.shields.io/badge/python-3.12-3776AB)
![fastapi](https://img.shields.io/badge/FastAPI-009688)
![react](https://img.shields.io/badge/React-Vite-61DAFB)

---

## ✨ Features

- ✅ **Grade prediction** from study time, past failures, absences, and period grades G1 & G2
- ✅ **Risk level**: Safe / Warning / At Risk, with a colour-coded result card
- ✅ **AI mentor tips** (Google Gemini): 3 short, supportive, actionable bullets per prediction
- ✅ **Advice caching**: each prediction's tips are generated once and stored
- ✅ **Accounts**: register, login (JWT), per-user private history
- ✅ **Forgot / reset password** by email (single-use, expiring token)
- ✅ **Prediction history** table with risk badges
- ✅ **Dashboard** with charts and a teacher role view
- ✅ **Input validation** on both client and server

---

## 🧱 Tech Stack

| Layer | Tools |
|---|---|
| ML | scikit-learn (Random Forest), pandas, joblib |
| Backend | FastAPI, Uvicorn, Pydantic, SQLAlchemy 2, SQLite |
| Auth | PyJWT (HS256), pwdlib + Argon2, OAuth2 password flow |
| AI | Google Gemini API (`google-genai` SDK) |
| Frontend | React, Vite, Tailwind CSS v4 |
| Tooling | Git, GitHub, VS Code |

---

## 🧠 The ML Model

- **Dataset:** UCI Student Performance (`student-mat.csv`)
- **Features:** `studytime`, `failures`, `absences`, `G1`, `G2`
- **Target:** `G3` (final grade, 0 to 20, pass mark = 10)
- **Model:** Random Forest Regressor (test R² ≈ **0.858**)

Quality metric:

$$R^2 = 1 - \frac{\sum_i (y_i - \hat{y}_i)^2}{\sum_i (y_i - \bar{y})^2}$$

Prediction is clipped to the valid grade range:

$$\hat{G}_3 \leftarrow \min\big(20,\ \max(0,\ \hat{G}_3)\big)$$

### Risk levels

$$
\text{risk}(\hat{G}_3)=
\begin{cases}
\text{Safe} & \hat{G}_3 \ge 12\\
\text{Warning} & 10 \le \hat{G}_3 < 12\\
\text{At Risk} & \hat{G}_3 < 10
\end{cases}
$$

### ⚠️ Known limitations

- G2 dominates the model: corr(G2, G3) ≈ 0.905, and 87.3% of students have |G3 − G2| ≤ 1.
  So the prediction mostly says "your final will be close to your second grade."
- Extreme or unrealistic inputs (e.g. 93 absences) can still return "Safe".
- Trained on one school's data (Portuguese maths students), so it may not generalise elsewhere.

---

## 🗂️ Project Structure

```
Prognose/
├── backend/
│   ├── app/
│   │   ├── main.py            # FastAPI app, /predict, /predictions, /advice
│   │   ├── database.py        # engine, session, Base, get_db
│   │   ├── models.py          # User, Prediction, Advice, PasswordResetToken
│   │   ├── schemas.py         # Pydantic request/response models
│   │   ├── security.py        # hashing, JWT create/decode
│   │   ├── deps.py            # get_current_user dependency
│   │   ├── routers/
│   │   │   └── auth.py        # register, login, me, forgot/reset password
│   │   └── services/
│   │       ├── llm_service.py # Gemini prompt + call
│   │       └── email_service.py # reset-link email sender
│   ├── student_marks_model.joblib
│   ├── requirements.txt
│   └── .env                   # secrets (NOT committed)
├── frontend/
│   └── src/
│       ├── api.js             # one place for all API calls + token handling
│       ├── App.jsx
│       └── components/        # AuthPage, PredictionForm, ResultCard,
│                              # AdviceCard, HistoryTable, Dashboard, ...
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.12+
- Node.js 20+
- Git
- A free Gemini API key from Google AI Studio

### 1. Clone

```bash
git clone https://github.com/<your-username>/prognose.git
cd prognose
```

### 2. Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

Create `backend/.env`:

```env
GEMINI_API_KEY=your_gemini_key
GEMINI_MODEL=gemini-3.5-flash-lite
SECRET_KEY=a_long_random_string
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Generate a strong `SECRET_KEY`:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Run:

```bash
uvicorn app.main:app --reload
```

API: http://127.0.0.1:8000 · Interactive docs: http://127.0.0.1:8000/docs

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

App: http://localhost:5173

---

## 🔌 API Overview

| Method | Endpoint | Auth | Purpose |
|---|---|---|---|
| GET | `/` | ❌ | Health check |
| POST | `/auth/register` | ❌ | Create account |
| POST | `/auth/login` | ❌ | Get JWT (form: `username` = email, `password`) |
| GET | `/auth/me` | ✅ | Current user |
| POST | `/auth/forgot-password` | ❌ | Send reset link (same reply whether or not email exists) |
| POST | `/auth/reset-password` | ❌ | Set new password with a reset token |
| POST | `/predict` | ✅ | Predict G3 and save |
| GET | `/predictions` | ✅ | Your history |
| POST | `/advice/{prediction_id}` | ✅ | AI tips (cached) |

Example `/predict` body:

```json
{ "studytime": 2, "failures": 0, "absences": 4, "G1": 11, "G2": 12 }
```

Validation ranges: `studytime` 1–4, `failures` 0–3, `absences` 0–93, `G1`/`G2` 0–20.

---

## 🔒 Security Notes

- ✅ Passwords hashed with **Argon2** (salted); never stored in plain text
- ✅ Login errors are identical for wrong email and wrong password, with a dummy hash to reduce timing leaks
- ✅ Every prediction / advice lookup checks **ownership** (no cross-user access)
- ✅ Reset tokens are **hashed in DB, single-use, short-lived (15 min)**
- ✅ Secrets only in `.env`, which is git-ignored
- ✅ Only grade numbers are sent to the LLM, with no name or email
- ⚠️ JWT is kept in `localStorage` (simple, but XSS-exposed). Production should use an httpOnly cookie.
- ⚠️ If a key ever leaks to GitHub: **revoke it and create a new one**.

---

## 🌍 Deployment

Live demo: _add link here_

Checklist: set env vars on the host, use a production database (PostgreSQL), run Alembic migrations, restrict CORS to the real frontend URL, serve over HTTPS.

---

## 📚 What This Project Teaches

- ML to production: saving a model and serving it behind an API
- REST design, validation, dependency injection (FastAPI)
- ORM and relational design (SQLAlchemy)
- Authentication: hashing, JWT, authorization, IDOR prevention
- Calling an LLM safely: system vs user prompt, caching, error handling
- React state, effects, props, and lifting state up
- Git workflow and secret hygiene

---

## 🛣️ Roadmap

- [ ] Alembic migrations
- [ ] httpOnly cookie auth
- [ ] Retrain with more features and data
- [ ] Prediction explanations (feature importance per student)
- [ ] Docker setup

---

## 📄 License

MIT. Educational project.

---

_Built step by step as a learning journey: ML basics → full-stack app. 🚀_
