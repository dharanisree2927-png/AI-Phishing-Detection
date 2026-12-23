import pandas as pd
import joblib
from urllib.parse import urlparse

# Load trained model
saved = joblib.load("phishing_model.pkl")
model = saved["model"]

def extract_features(url):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    url_length = len(url)
    https = 1 if parsed.scheme == "https" else 0
    has_at_symbol = 1 if "@" in url else 0
    has_hyphen = 1 if "-" in domain else 0

    suspicious_words_list = [
        "login", "verify", "update", "secure",
        "account", "bank", "password"
    ]

    suspicious_words = sum(
        1 for word in suspicious_words_list
        if word in url.lower()
    )

    return [[
        url_length,
        https,
        has_at_symbol,
        has_hyphen,
        suspicious_words
    ]]


print("====================================")
print(" AI PHISHING DETECTION SYSTEM")
print("====================================")

website = input("Enter website URL: ")

features = extract_features(website)

prediction = model.predict(
    pd.DataFrame(
        features,
        columns=[
            "url_length",
            "https",
            "has_at_symbol",
            "has_hyphen",
            "suspicious_words"
        ]
    )
)

print("\nSECURITY ANALYSIS")
print("-----------------")

if prediction[0] == 1:
    print("Warning: Potential Phishing Website")
else:
    print("Prediction: Potentially Legitimate Website")

print("\nAnalysis completed.")