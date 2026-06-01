import json, hashlib

all_records = []

for i in range(1, 6):
    with open(f"page{i}.json", "rb") as f:
        obj = json.load(f)
        all_records.extend(obj["data"])

print("records:", len(all_records))

canonical = json.dumps(all_records, separators=(",", ":"), ensure_ascii=False).encode()
print("sha256:", hashlib.sha256(canonical).hexdigest())
