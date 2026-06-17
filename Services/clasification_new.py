class DocumentClassifier:
    def classify(self, raw_text):
        raw_text = raw_text or ""

        a_indicators = [
            "הפסקה",
            "% 125",
            "% 150",
            "100%",
            "מקום",
            "בונוס",
            "נסיעות",
            "סה\"כ שעות",
            "כניסה",
            "יציאה",
        ]

        n_indicators = [
            "מחיר לשעה",
            "סה\"כ לתשלום",
            "כרטיס עובד לחודש",
            "סה\"כ ימי",
            "שכר",
            "עלות",
        ]

        if "כרטיס עובד לחודש" in raw_text:
            return "N"
        if any(word in raw_text for word in ["100%", "125%", "150%"]):
            return "A"

        a_score = sum(1 for word in a_indicators if word in raw_text)
        n_score = sum(1 for word in n_indicators if word in raw_text)

        if a_score > n_score:
            return "A"
        if n_score > a_score:
            return "N"

        return "A"
