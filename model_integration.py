from transformers import pipeline

# Load model offline from local folder
classifier = pipeline("text-classification", model="./local_model")

def classify_claim(claim_text):
    """
    Input: claim text (string)
    Output: tuple -> (Verdict, Confidence)
    """
    result = classifier(claim_text)[0]
    verdict = result['label']
    confidence = round(result['score'], 2)
    return verdict, confidence
