from feature_extractor import extract_features
from threat_analyzer import analyze
from recommendation_engine import recommend
from database import insert_log

def run_analysis():
    with open("logs/system.log") as f:
        logs = f.read()

    features = extract_features(logs)
    probability = analyze(features)

    risk = (
        "Low" if probability < 0.3
        else "Medium" if probability < 0.7
        else "High"
    )

    solution = recommend(probability)

    insert_log({
        **features,
        "threat_probability": probability,
        "risk_level": risk,
        "recommendation": solution
    })

    return probability, risk, solution