from transformers import pipeline

# Load model from Hugging Face (needs internet this one time)
classifier = pipeline("text-classification", model="Amanpradhan1/health-fact-check-model")

# Save model & tokenizer locally
classifier.model.save_pretrained("./local_model")
classifier.tokenizer.save_pretrained("./local_model")

print("Model saved locally in ./local_model")
