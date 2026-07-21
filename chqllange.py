import hashlib
import time

# Vulnerable predictable salt: hour-based timestamp
def generate_salt(ts):
    return str(int(ts // 3600))

# The flag (hidden from players)
FLAG = "CTF{predictable_salt_is_bad}"

def hash_flag(flag, ts):
    salt = generate_salt(ts)
    return hashlib.sha1((salt + flag).encode()).hexdigest()

if __name__ == "__main__":
    # Simulate server timestamp
    server_ts = 1721500000  # Example timestamp

    salted_hash = hash_flag(FLAG, server_ts)

    print("=== Salty Secrets Crypto Challenge ===")
    print("Salted SHA1 Hash:", salted_hash)
    print("Timestamp:", server_ts)
    print("Hint: Salt = floor(timestamp / 3600)")
