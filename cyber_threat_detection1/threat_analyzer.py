from pgmpy.inference import VariableElimination
from bayesian_model import create_model

model = create_model()
infer = VariableElimination(model)

def analyze(features):
    result = infer.query(
        variables=['Attack'],
        evidence={
            'FailedLogin': features['failed_login'],
            'HighTraffic': features['high_traffic'],
            'SuspiciousIP': features['suspicious_ip']
        }
    )
    probability = result.values[1]
    return probability
