import ipaddress
import re
from urllib.parse import urlparse

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly",
    "is.gd", "buff.ly", "cutt.ly", "rb.gy"
}

SUSPICIOUS_WORDS = {
    "login", "verify", "update", "secure", "account", "password",
    "banking", "confirm", "wallet", "free", "bonus", "gift"
}

def analyze_url(raw_url):
    """Analyze URL text only. This function does not visit or open the website."""
    if not raw_url:
        return {"valid": False, "error": "Please enter a website URL."}

    candidate = raw_url if "://" in raw_url else "https://" + raw_url
    parsed = urlparse(candidate)
    host = (parsed.hostname or "").lower()

    if not host or "." not in host:
        return {"valid": False, "error": "Enter a valid domain, for example example.com."}

    score = 0
    reasons = []

    if parsed.scheme != "https":
        score += 15
        reasons.append("The URL does not use HTTPS.")

    if "@" in parsed.netloc:
        score += 20
        reasons.append("The URL contains an @ symbol, which can hide the real destination.")

    try:
        ipaddress.ip_address(host)
        score += 25
        reasons.append("The website uses an IP address instead of a normal domain.")
    except ValueError:
        pass

    if len(raw_url) > 75:
        score += 10
        reasons.append("The URL is unusually long.")

    if host.startswith("xn--") or ".xn--" in host:
        score += 15
        reasons.append("The domain uses encoded international characters.")

    if host in SHORTENERS:
        score += 20
        reasons.append("The URL uses a known link-shortening service.")

    found_words = sorted(word for word in SUSPICIOUS_WORDS if word in raw_url.lower())
    if found_words:
        score += min(20, 5 * len(found_words))
        reasons.append("The URL contains sensitive or urgent words: " + ", ".join(found_words) + ".")

    if raw_url.count("-") >= 3:
        score += 10
        reasons.append("The URL contains several hyphens.")

    score = min(score, 100)

    if score >= 50:
        risk = "High Risk"
        message = "This URL has several warning signs. Avoid entering personal information."
    elif score >= 25:
        risk = "Suspicious"
        message = "This URL has some warning signs. Verify the domain independently."
    else:
        risk = "Lower Risk"
        message = "Few warning signs were detected, but this does not guarantee the website is safe."

    if not reasons:
        reasons.append("No common URL warning signs were detected.")

    return {
        "valid": True,
        "score": score,
        "risk": risk,
        "message": message,
        "reasons": reasons
    }
