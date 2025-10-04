from model_integration import classify_claim

# Test a few fitness claims
claims = [
    "Sit-ups burn belly fat",
    "Creatine damages kidneys",
    "Carbs make you fat"
]

for claim in claims:
    verdict, confidence = classify_claim(claim)
    print(f"Claim: {claim}")
    print(f"Verdict: {verdict}, Confidence: {confidence}\n")
