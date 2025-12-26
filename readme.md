# Gemini API Key Generator (Google Cloud)

Automated generator untuk membuat **multiple Gemini API Keys** menggunakan  
**Google Cloud API Keys API** + **Python**.

Project ini dibuat untuk kebutuhan:
- API key rotation
- Pemisahan key per environment (dev / staging / prod)
- Otomasi DevSecOps / CI/CD
- Integrasi dengan aplikasi (server, n8n, automation, dll)

---

## ✨ Fitur
- Generate multiple API key secara otomatis
- Restrict API key hanya ke **Gemini (Generative Language API)**
- Menggunakan **Application Default Credentials (ADC)**
- Aman untuk workflow DevSecOps

---

## 🧩 Environment
- OS: Windows
- Python: 3.14 (64-bit)
- Auth: Google Cloud **Application Default Credentials (ADC)**
- Tools:
  - Google Cloud SDK (`gcloud`)
  - Python `requests`
- Project Number: **123456789**
- IAM Role: **Owner**

---

## 📦 Prerequisites

### 1. Install Python dependency
```bash
python -m pip install requests

```
### 2. Install & verifikasi Google Cloud SDK

```python
(New-Object Net.WebClient).DownloadFile("https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe", "$env:Temp\GoogleCloudSDKInstaller.exe")

& $env:Temp\GoogleCloudSDKInstaller.exe

gcloud --version

```
### 3. Buat Project di GCP dan catat nomornya
- buat project baru jika belum punya project kemudian catatat project no 
- Jika sudah ada, catat project nomor
- masukan Project no, ke dalam file generate-apikey.py pada bagian 
  PROJECT_NUMBER = "123456789"  # WAJIB project number


### 4. Login ADC
```bash
    gcloud auth application-default login </br>
    gcloud auth application-default print-access-token
```

### 5. Set quota project (WAJIB)
```bash
gcloud auth application-default set-quota-project 123456789
```

### 6. Enable API Keys API
```bash
gcloud services enable apikeys.googleapis.com --project 123456789

(Optional tapi disarankan)

gcloud services enable generativelanguage.googleapis.com --project 123456789
```

### 7. Cara Menjalankan
```bash
python generate-apikey.py
```

### 8. Output yang Diharapkan
```bash
[
  {
    "name": "projects/123456789/locations/global/keys/gemini-rot-1",
    "displayName": "gemini-rot 1",
    "keyString": "AIzaSyAMX2AG4tbsazhcwhUMOMqkOE-GM4_ZMn4"
  },
  {
    "name": "projects/123456789/locations/global/keys/gemini-rot-2",
    "displayName": "gemini-rot 2",
    "keyString": "AIzaSyALNzW1yX9nER5oTljdf85jzZ0IQzU8O_8"
  },
  {
    "name": "projects/123456789/locations/global/keys/gemini-rot-3",
    "displayName": "gemini-rot 3",
    "keyString": "AIzaSyA4BvnnxNSFQczt6eEVMNl-FlReroYuGcw"
  },
  {
    "name": "projects/123456789/locations/global/keys/gemini-rot-4",
    "displayName": "gemini-rot 4",
    "keyString": "AIzaSyDlDop_qMDAY8IT6skLZQLRckZl22NLm9g"
  },
  {
    "name": "projects/123456789/locations/global/keys/gemini-rot-5",
    "displayName": "gemini-rot 5",
    "keyString": "AIzaSyB35ptn_pkDXTBJ3LBCwPUj4sFJivcGZrQ"
  }
]
```

