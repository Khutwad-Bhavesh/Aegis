import requests
import json

DETECTOR = "http://localhost:8000"
VAULT    = "http://localhost:8001"
ANOMALY  = "http://localhost:8002"

def full_pipeline(text: str, user: str = "demo_user"):
    print("\n=== STEP 1: DETECT + MASK ===")
    r1 = requests.post(f"{DETECTOR}/analyze", json={"text": text})
    d1 = r1.json()
    print(f"Masked: {d1['masked']}")
    print(f"Entities: {[e['entity'] for e in d1['entities']]}")

    print("\n=== STEP 2: ENCRYPT ===")
    r2 = requests.post(f"{VAULT}/encrypt", json={"user": user, "data": d1["masked"]})
    d2 = r2.json()
    print(f"Vault response: {d2}")
    print(f"Ciphertext: {d2['ciphertext'][:40]}...")
    print(f"Shares generated: {len(d2['shares'])}")

    print("\n=== STEP 3: ANOMALY CHECK ===")
    r3 = requests.post(f"{ANOMALY}/analyze", json={
        "user": user,
        "action": "data_access",
        "entities": [e["entity"] for e in d1["entities"]]
    })
    d3 = r3.json()
    print(f"Flagged: {d3['flagged']}")
    print(f"Risk score: {d3['risk_score']}")
    print(f"Reason: {d3['reason']}")

    print("\n=== STEP 4: LEDGER CHECK ===")
    r4 = requests.get(f"{VAULT}/ledger")
    d4 = r4.json()
    print(f"Chain valid: {d4['valid']}")
    print(f"Total entries: {len(d4['chain'])}")

    return {
        "masked":      d1["masked"],
        "entities":    d1["entities"],
        "encrypted":   d2["ciphertext"][:20] + "...",
        "flagged":     d3["flagged"],
        "risk_score":  d3["risk_score"],
        "chain_valid": d4["valid"]
    }

if __name__ == "__main__":
    result = full_pipeline(
        "Patient Rahul Sharma, Aadhaar: 1234 5678 9012, "
        "Phone: 9876543210, Email: rahul@example.com, "
        "Policy: LIC-2024-889923"
    )
    print("\n=== FINAL RESULT ===")
    print(json.dumps(result, indent=2))
