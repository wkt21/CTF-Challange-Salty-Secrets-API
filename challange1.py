import hashlib
import time

# Hidden from players
GLOBAL_SALT = "GLOBAL_SALT_2026"
FLAG = "CTF{multi_salt_still_weak}"

def user_salt(username):
    # Per-user salt (looks reasonable)
    return "USR_" + hashlib.md5(username.encode()).hexdigest()[:8]

def time_salt(ts):
    # Predictable time-based salt (weak)
    return "T_" + str(int(ts // 600))  # 10-minute buckets

def hash_flag(username, ts):
    us = user_salt(username)
    tsalt = time_salt(ts)
    data = us + GLOBAL_SALT + tsalt + FLAG
    return hashlib.sha1(data.encode()).hexdigest()

if __name__ == "__main__":
    username = "victim"
    server_ts = 1721505000  # example timestamp

    final_hash = hash_flag(username, server_ts)

    print("=== Layered Lies Crypto Challenge ===")
    print("Username:", username)
    print("Timestamp:", server_ts)
    print("Final SHA1 Hash:", final_hash)
    print("Hint: Multiple salts are used (user, global, time-based).")
    print("Flag format: CTF{...}")
