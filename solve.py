import hashlib

salted_hash = "PUT_HASH_HERE"
timestamp = 1721500000

def generate_salt(ts):
    return str(int(ts // 3600))

salt = generate_salt(timestamp)

# Example brute-force space (you can expand this)
charset = "abcdefghijklmnopqrstuvwxyz_"
prefix = "CTF{"
suffix = "}"

def sha1(x):
    return hashlib.sha1(x.encode()).hexdigest()

# Brute-force the middle of the flag
def brute():
    for a in charset:
        for b in charset:
            for c in charset:
                candidate = f"{prefix}{a}{b}{c}{suffix}"
                if sha1(salt + candidate) == salted_hash:
                    print("FOUND:", candidate)
                    return

brute()
