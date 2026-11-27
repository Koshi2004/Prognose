from app.services.llm_service import generate_advice

print(
    generate_advice(
        g1=8, g2=9, studytime=1, failures=1, absences=12,
        predicted_g3=8.4, risk_level="At Risk",
    )
)