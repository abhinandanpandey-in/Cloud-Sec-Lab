# Cloud Security: S3 Misconfiguration & IAM Privilege Escalation (Module 19)

## 🎯 Executive Summary
This laboratory demonstrates one of the most prevalent and devastating vulnerabilities in cloud environments: **Insecure Cloud Storage and IAM Credential Leakage**. It illustrates how a misconfigured Amazon S3 bucket (or Azure Blob/GCP Storage) with public directory listing enabled can expose sensitive backup files like `.aws/credentials`. The lab further demonstrates how an attacker can parse these exposed credentials to assume highly privileged Identity and Access Management (IAM) roles and compromise the broader cloud infrastructure.

[Image of AWS S3 bucket misconfiguration and IAM credential leakage attack path]

---

## 🏗️ Technical Architecture

### 1. The Vulnerable Cloud Environment (`s3_simulator.py`)
A simulated cloud backend featuring:
* **Public S3 Bucket:** Misconfigured to allow public directory listing, exposing a developer's accidental backup of their local `.aws/credentials` file.
* **Internal IAM API:** An endpoint that expects valid AWS Secret Keys to grant administrative access and return sensitive production infrastructure details (e.g., RDS database passwords).

### 2. The Cloud Exploiter (`cloud_enum.py`)
An automated exploitation script that performs a multi-stage attack:
* **Phase 1 (Enumeration):** Scans the public bucket and identifies the exposed credentials file.
* **Phase 2 (Extraction):** Downloads the file and uses Regular Expressions to parse out the `aws_secret_access_key`.
* **Phase 3 (Privilege Escalation):** Forges a request to the internal IAM API using the stolen secret key to assume the `Cloud_Administrator` role and exfiltrate the production database credentials.

---

## 🛡️ Remediation & Architectural Defense
Securing cloud infrastructure requires strict access controls and continuous monitoring.

### The Professional Fix
1.  **Block Public Access:** Enforce "Block Public Access" settings at the account and bucket level for all S3 buckets. 
2.  **Principle of Least Privilege (PoLP):** IAM roles should only have the exact permissions necessary for their function. Never use root or full-administrator keys for standard application tasks.
3.  **Secret Management:** Never store secrets in plaintext files. Use dedicated services like AWS Secrets Manager, HashiCorp Vault, or Azure Key Vault.
4.  **Cloud Security Posture Management (CSPM):** Deploy automated tools to continuously scan cloud environments for misconfigurations like publicly readable storage or exposed `.env` files.

---

## 🛠️ Laboratory Execution Steps

### 1. Clone the Repository
```bash
git clone [https://github.com/abhinandanpandey-in/Cloud-Sec-Lab.git](https://github.com/abhinandanpandey-in/Cloud-Sec-Lab.git)
cd Cloud-Sec-Lab
```

2. Initialize the Environment
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install flask requests
```
3. Execute the Exploit
 1 Boot the Cloud Environment: Run python s3_simulator.py (Runs on port 5064).

 2 Launch the Attacker Script: In a separate terminal, run python cloud_enum.py.

 3 Observe the Breach: The script will enumerate the  bucket, download the leaked AWS keys,
   and hit the internal IAM endpoint to dump the production RDS database credentials.
