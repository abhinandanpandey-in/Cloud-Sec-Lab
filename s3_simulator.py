# s3_simulator.py - Vulnerable Cloud Storage & IAM API
from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated Cloud Storage (S3 Bucket) Database
CLOUD_BUCKET = {
    "public/logo.png": "PNG_DATA_89504E47...",
    "public/index.html": "<html>Welcome to our Cloud App</html>",
    # VULNERABILITY: A developer backed up their local machine to the public bucket
    "backup/.aws/credentials": "[default]\naws_access_key_id=AKIAIOSFODNN7EXAMPLE\naws_secret_access_key=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
}

@app.route('/', methods=['GET'])
def list_bucket():
    """Simulates an S3 bucket with public directory listing enabled."""
    return jsonify({
        "BucketName": "enterprise-prod-assets",
        "Files": list(CLOUD_BUCKET.keys())
    }), 200

@app.route('/<path:filepath>', methods=['GET'])
def get_file(filepath):
    """Simulates downloading a file from the S3 bucket."""
    if filepath in CLOUD_BUCKET:
        return CLOUD_BUCKET[filepath], 200
    return "404 NoSuchKey", 404

# --- Secure Cloud Backend API ---
@app.route('/api/iam/assume-role', methods=['POST'])
def assume_admin_role():
    """Simulates an internal AWS API endpoint for privileged access."""
    auth_header = request.headers.get('Authorization')
    
    # The API expects the exact secret key leaked in the S3 bucket
    if auth_header == "Bearer wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY":
        return jsonify({
            "Status": "Success",
            "Role": "Cloud_Administrator",
            "Message": "IAM Role assumed. Full infrastructure access granted.",
            "Sensitive_Data": {
                "production_db": "prod-db.cluster-c123.us-east-1.rds.amazonaws.com",
                "db_password": "SuperSecretAdminPassword123!"
            }
        }), 200
    else:
        return jsonify({"Error": "AccessDenied"}), 403

if __name__ == '__main__':
    print("[SERVER] AWS S3 Bucket Simulator running on port 5064...")
    app.run(port=5064)