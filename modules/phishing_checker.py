
import re
from urllib.parse import urlparse


def check_phishing(text):

    results = []

    suspicious_words = [
        "urgent",
        "winner",
        "won",
        "prize",
        "free",
        "verify your account",
        "click here",
        "claim now"
    ]

    text_lower = text.lower()

    for word in suspicious_words:
        if word in text_lower:
            results.append(
                f"Suspicious word detected: {word}"
            )

    urls = re.findall(
        r'https?://[^\s]+|www\.[^\s]+',
        text,
        re.IGNORECASE
    )

    for url in urls:

        if url.lower().startswith("www."):
            url = "http://" + url

        parsed_url = urlparse(url)

        if parsed_url.scheme != "https":
            results.append("URL is not using HTTPS.")

    if results:
        status = "Suspicious"
    else:
        status = "No common phishing indicators detected"

    return results, status
