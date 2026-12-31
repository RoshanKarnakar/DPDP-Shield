
from app.pii.detector import detect_pii


sample_text = """
Customer Details:

Name: Rahul Sharma
Phone: 9876543210
Email: rahul@example.com
PAN: ABCDE1234F
Aadhaar: 1234 5678 9012
UPI: rahul@okaxis
Bank IFSC: SBIN0001234
"""

results = detect_pii(sample_text)

print("\n========== PII DETECTION RESULTS ==========\n")

for result in results:
    print(
        f"Type: {result['entity_type']} | "
        f"Value: {result['value']} | "
        f"Start: {result['start']} | "
        f"End: {result['end']}"
    )

print("\nTotal entities detected:", len(results))
