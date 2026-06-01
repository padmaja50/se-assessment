import json, hashlib, base64

records = []

for i in range(1, 6):
    with open(f"page{i}.json", "r") as f:
        records.extend(json.load(f)["data"])

print("records:", len(records))

variants = {}

variants["json_array_compact"] = json.dumps(records, separators=(",", ":")).encode()
variants["joined_no_sep"] = "".join(records).encode()
variants["joined_newline"] = "\n".join(records).encode()
variants["joined_comma"] = ",".join(records).encode()
variants["decoded_bytes_concat"] = b"".join(base64.b64decode(x) for x in records)

for name, data in variants.items():
    print(name, hashlib.sha256(data).hexdigest())
