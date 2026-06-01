SE Assessment Recon

Base URL:
https://ca-seassessment-api-dev.happywater-190f264d.northcentralus.azurecontainerapps.io

Health:
GET /api/v1/health -> 200

Protected endpoints:
GET /api/v1/dataset -> 401
GET /api/v1/submit -> 401
GET /api/v1/challenges -> 401

404 endpoints:
GET /api/v1/time
GET /api/v1/status
GET /api/v1/me
GET /api/v1/submissions
GET /docs
GET /openapi.json

Submission types discovered:
- content_hash
- decrypted_hash
- analysis
- repo
- transcript
- algorithm_answer

Dataset:
- page=1
- page_size=25
- total=500
- has_more=true
- data appears encrypted/base64 encoded
Stats endpoint discovered:
GET /api/v1/stats

Response:
- api_requests: 4
- dataset_records: 500
- elapsed_seconds: 1450
- remaining_seconds: 9349
- assessment_started_at: 2026-06-01T02:39:15Z
- assessment_expires_at: 2026-06-01T05:39:15Z

Dataset pagination confirmed:
- page=1 works
- page=2 works
- page=3 works
- each page returns 25 records
- total records: 500
- total pages: 20
- response fields: data, has_more, page, page_size, total

Batch endpoint:
- batch=true requires range parameter
- range=0-99 works
- range=100-199 rejected as invalid range format
- Decision: use normal page pagination for reliability
Layer 1 - content_hash

Successfully solved Layer 1.

Method:
- Retrieved all 500 encrypted records.
- Saved responses as page1.json to page5.json.
- Decoded all Base64 ciphertext records.
- Concatenated decoded bytes.
- Calculated SHA256 hash.

Correct content_hash:
fe9943568b6ecc12a3ef57c765a8cf45bafe50ac0f5906670e12fa453bc66f56

Submission result:
{
  "correct": true,
  "layer": 1,
  "message": "Correct!"
}
Final status:
- Layer 1 content_hash solved.
- Layer 4 analysis submitted successfully.
- Transcript type accepted.
- Layer 2 decrypted_hash investigated but not solved.
- Tried multiple endpoint discoveries and ciphertext hash/decode variants.
