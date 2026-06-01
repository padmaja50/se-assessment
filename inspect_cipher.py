import json, base64
from collections import Counter

records = []
for i in range(1, 6):
    records += json.load(open(f"page{i}.json"))["data"]

decoded = [base64.b64decode(x) for x in records]

print("records", len(decoded))
print("lengths", Counter(len(x) for x in decoded))
print("first length", len(decoded[0]))
print("first 32 bytes hex", decoded[0][:32].hex())
print("last 16 bytes hex", decoded[0][-16:].hex())
print("unique first 12-byte nonces", len(set(x[:12] for x in decoded)))
print("unique first 16-byte blocks", len(set(x[:16] for x in decoded)))
