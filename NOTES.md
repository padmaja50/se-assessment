# SE Assessment

## Candidate

Padmaja Boddapati

## Objective

Complete the API-based engineering assessment by discovering endpoints, analyzing the dataset, solving challenge layers, and documenting the investigation process.

## Environment

* Base URL: https://ca-seassessment-api-dev.happywater-190f264d.northcentralus.azurecontainerapps.io
* Tooling: Postman, Python 3, Git, GitHub
* Operating System: Kali Linux

## Reconnaissance

### Accessible Endpoints

* GET /api/v1/health → 200 OK
* GET /api/v1/dataset → Authentication Required
* POST /api/v1/submit → Authentication Required
* GET /api/v1/challenges → Authentication Required
* GET /api/v1/stats → Available after authentication

### Submission Types Discovered

* content_hash
* decrypted_hash
* analysis
* repo
* transcript
* algorithm_answer

## Dataset Analysis

Dataset characteristics:

* Total records: 500
* Data format: Base64-encoded encrypted records
* Pagination supported
* Batch mode available with range restrictions

### Dataset Investigation

* Retrieved all dataset records
* Exported responses for offline analysis
* Decoded Base64 ciphertext records
* Performed hash and structural analysis using Python
* Investigated ciphertext length, entropy, and record structure

## Layer 1 Solution (Completed)

Method:

1. Retrieved all 500 records
2. Decoded Base64 ciphertext
3. Concatenated decoded bytes
4. Generated SHA256 hash

Correct Content Hash:

fe9943568b6ecc12a3ef57c765a8cf45bafe50ac0f5906670e12fa453bc66f56

Result:

* Layer 1 completed successfully

## Layer 4 Analysis (Completed)

Submitted multiple observations regarding:

* Dataset structure
* Ciphertext characteristics
* Record consistency
* Encryption indicators

Result:

* Layer 4 accepted successfully

## Additional Investigation

Performed:

* Endpoint enumeration
* Dataset pagination analysis
* Batch retrieval analysis
* Ciphertext structure inspection
* Hash variant testing
* Individual record analysis
* Submission type discovery

## Repository Contents

* README.md
* NOTES.md
* compute_hash.py
* hash_variants.py
* inspect_cipher.py
* layer2_guess.py

## Final Status

| Layer      | Status       |
| ---------- | ------------ |
| Layer 1    | Completed    |
| Layer 2    | Investigated |
| Layer 3    | Investigated |
| Layer 4    | Completed    |
| Transcript | Accepted     |
| Repository | Submitted    |

## Notes

This repository documents the methodology, scripts, observations, and findings generated during the assessment process.
