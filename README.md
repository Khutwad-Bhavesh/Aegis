# AEGIS
### AI-Enabled Guard for Insurance & Sensitive data

AEGIS is a 5-layer intelligent data protection middleware built for insurance enterprises. 
It automatically detects, masks, encrypts, and monitors sensitive PII in real time — 
fully on-device, no mandatory cloud dependency.

Built for TATA AIA | PS-S26 | Vidyalankar Polytechnic Hackathon 2026

---

## What it does

An employee tries to export customer records containing Aadhaar, PAN, and bank details.
AEGIS intercepts the data, masks sensitive fields, encrypts the output, splits the key 
across 5 authorized personnel, and flags the anomalous behavior — all within seconds.

---

## 5 Layers

| Layer | Name | What it does |
|---|---|---|
| 1 | AI Detector | BERT NER + regex detects PII in text, PDFs, CSVs |
| 2 | Vault | AES-256 encryption + permissioned ledger |
| 3 | Mesh Transfer | Ephemeral LAN transfer, no internet required |
| 4 | Key Recovery | Shamir Secret Sharing — 5 shares, threshold 3 |
| 5 | Anomaly Monitor | Phi-3 Mini LLM flags suspicious access + audit trail |

---

## Tech Stack

Python · FastAPI · BERT NER · AES-256 · Shamir Secret Sharing · Phi-3 Mini · Ollama · SQLite · HTML/CSS/JS

---

## Team

| Name | Role |
|---|---|
| Bhavesh Khutwad | Lead Dev — Layer 1, Integration |
| Pranav Mehendale | Layer 2 + 4 — Encryption, Key Recovery |
| Atharva Pawaskar | Layer 5 — Anomaly Detection |
| Mohd Saad Khan | Dashboard UI |
| Saad Sharif Kazi | Dashboard UI + Testing |
| Tanishka Salve | Documentation + Presentation |

---

## License
MIT
# Aegis
# Aegis
