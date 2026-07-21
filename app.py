from flask import Flask, request, jsonify
import hashlib
import time

app = Flask(__name__)

# Hidden from players
GLOBAL_SALT = "GLOBAL_SALT_2026"
FLAG = "CTF{multi_salt_web_api}"

def user_salt(username):
    return "USR_" + hashlib.md5(username.encode()).hexdigest()[:8]

def time_salt(ts):
    return "T_" + str(int(ts // 600))  # 10-minute buckets

def hash_flag(username, ts):
    us = user_salt(username)
    tsalt = time_salt(ts)
    data = us + GLOBAL_SALT + tsalt + FLAG
    return hashlib.sha1(data.encode()).hexdigest()

@app.route("/hash", methods=["GET"])
def get_hash():
    username = request.args.get("user", "guest")
    server_ts = int(time.time())

    final_hash = hash_flag(username, server_ts)

    return jsonify({
        "username": username,
        "timestamp": server_ts,
        "hash": final_hash,
        "hint": "Multiple salts are used (user, global, time-based). Flag format: CTF{...}"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
