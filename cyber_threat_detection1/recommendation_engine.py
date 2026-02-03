def recommend(probability):
    if probability < 0.3:
        return "Low Risk: Monitor system activity."
    elif probability < 0.7:
        return "Medium Risk: Enable rate limiting and monitor IPs."
    else:
        return "High Risk: Block IP, alert admin, enforce password reset."
