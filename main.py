import sys

# Fastest run-length encoder: one line of lowercase letters in,
# aaabbc -> a3b2c1 out. The inner loop walks bytes and only
# touches the output list only when a run actually ends.
data = sys.stdin.buffer.read().strip()
out = []
append = out.append
prev = -1
count = 0
for byte in data:
    if byte == prev:
        count += 1
    else:
        if prev != -1:
            append(bytes((prev,)) + str(count).encode())
        prev = byte
        count = 1
if prev != -1:
    append(bytes((prev,)) + str(count).encode())
sys.stdout.buffer.write(b"".join(out) + b"\n")
