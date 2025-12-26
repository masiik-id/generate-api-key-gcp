import time
import json
import subprocess
import requests

import os

PROJECT_NUMBER = "123456789"  # WAJIB project number
COUNT = 5
PREFIX = "gemini-rot"
RESTRICT_TO_GEMINI = True

print("RUNNING FILE:", os.path.abspath(__file__))
print("GCLOUD PATH:", GCLOUD)

#where gcloud
#C:\Users\Arief\AppData\Local\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd
GCLOUD = r"C:\Users\Arief\AppData\Local\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd"  # sesuaikan dari output where
ADC_PATH = os.path.expanduser(r"~\AppData\Roaming\gcloud\application_default_credentials.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = ADC_PATH


API = "https://apikeys.googleapis.com/v2"

def access_token() -> str:
    return subprocess.check_output(
        [GCLOUD, "auth", "application-default", "print-access-token"],
        text=True
    ).strip()


def auth_headers() -> dict:
    return {
        "Authorization": f"Bearer {access_token()}",
        "Content-Type": "application/json",
        "X-Goog-User-Project": PROJECT_NUMBER,  # <— ini kunci
    }


def create_key(i: int) -> dict:
    key_id = f"{PREFIX}-{i}"
    display_name = f"{PREFIX} {i}"

    payload = {"displayName": display_name}
    if RESTRICT_TO_GEMINI:
        payload["restrictions"] = {
            "apiTargets": [{"service": "generativelanguage.googleapis.com"}]
        }

    # CreateKey -> long-running operation :contentReference[oaicite:8]{index=8}
    r = requests.post(
        f"{API}/projects/{PROJECT_NUMBER}/locations/global/keys",
        params={"keyId": key_id},
        headers=auth_headers(),
        data=json.dumps(payload),
        timeout=30,
    )

    if not r.ok:
        print("STATUS:", r.status_code)
        print("BODY:", r.text)
    
    r.raise_for_status()
    op_name = r.json()["name"]

    # Poll operation
    while True:
        op = requests.get(f"{API}/{op_name}", headers=auth_headers(), timeout=30)
        op.raise_for_status()
        data = op.json()
        if data.get("done"):
            key = data.get("response", {})
            # keyString tersedia saat done :contentReference[oaicite:9]{index=9}
            return key
        time.sleep(1)

def main():
    results = []
    for i in range(1, COUNT + 1):
        key = create_key(i)
        results.append({
            "name": key.get("name"),
            "displayName": key.get("displayName"),
            "keyString": key.get("keyString"),
        })

    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
