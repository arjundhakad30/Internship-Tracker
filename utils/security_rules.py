def rule_based_security(row):
    email = str(row.get("email", "")).lower()
    link = str(row.get("link", "")).lower()

    suspicious_words = ["fees", "payment", "register", "deposit"]

    if any(word in link for word in suspicious_words):
        return "Suspicious"

    if email.endswith("@gmail.com") or email.endswith("@yahoo.com"):
        return "Possibly Unsafe"

    return "Safe"
