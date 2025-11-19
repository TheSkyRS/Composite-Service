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