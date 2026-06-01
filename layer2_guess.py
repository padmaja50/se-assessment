import json, base64, hashlib

records = []
for i in range(1, 6):
    records += json.load(open(f"page{i}.json"))["data"]

decoded = [base64.b64decode(x) for x in records]

variants = {
    "all_decoded_bytes": b"".join(decoded),
    "strip_first_12_last_16": b"".join(x[12:-16] for x in decoded),
    "strip_first_16_last_16": b"".join(x[16:-16] for x in decoded),
    "strip_last_16": b"".join(x[:-16] for x in decoded),
    "strip_first_16": b"".join(x[16:] for x in decoded),
}

for name, data in variants.items():
    print(name, hashlib.sha256(data).hexdigest(), len(data))
