# 🧩 Composite Microservice

The **Composite Microservice** serves as a lightweight routing layer that unifies all API paths from **MS1 (Donor Registry)** and **MS2 (Recipient Waitlist)** under a single service endpoint.

📍 **Composite Service URL:**  
<https://composite-service-730071231868.us-central1.run.app/docs>

---

## 📘 What This Service Does

The composite microservice does **not** implement its own business logic.  
Instead, it:

### ✔️ 1. Mirrors all endpoints from MS1 and MS2  
All routes from:

- **MS1: Donor Registry**
- **MS2: Recipient Waitlist**

…are duplicated in this composite service.

When a request arrives, the composite service **delegates the call** to the corresponding microservice based on the path.

This provides a **single unified API surface** without modifying any underlying logic.

### ✔️ 2. Offers an additional aggregated endpoint  
The composite service also includes one extra helper API:

- **Fetch both Needs (from MS2) and Organs (from MS1) in parallel (using threads)**

This endpoint may be useful for **MS3 (Matchmaking)** or for debugging during development.

---

## ⚠️ About the OpenAPI Docs

Due to routing-level delegation and some technical limitations, the composite service’s own OpenAPI documentation is **not fully detailed**.

- ✔ API requests **work correctly**
- ⚠ Documentation (schemas, examples, detailed definitions) is **not fully shown**

If you need full API details, please refer to the OpenAPI docs of the underlying services:

### 🔗 MS1 – Donor Registry API Docs  
https://donor-registry-service-730071231868.us-central1.run.app/docs

### 🔗 MS2 – Recipient Waitlist API Docs  
https://recipient-waitlist-service-695815011556.us-east1.run.app/docs

---

## 🚀 Run

```bash
# local
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python main.py
open http://localhost:8080/docs

# docker related
docker build --platform linux/amd64 -t yonghaolin/composite-service:latest .
docker push yonghaolin/composite-service:latest

# cloud run
gcloud run deploy composite-service \
  --image docker.io/yonghaolin/composite-service:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars MS1_BASE_URL="https://donor-registry-service-730071231868.us-central1.run.app" \
  --set-env-vars MS2_BASE_URL="https://recipient-waitlist-service-695815011556.us-east1.run.app"
```