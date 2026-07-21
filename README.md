# CTF-Challange-Salty-Secrets-API
A Hack The Box API Challange
<img width="1536" height="1024" alt="Copilot_20260721_153816" src="https://github.com/user-attachments/assets/e7dfb676-e9cc-436d-8d33-1ad5e184d0c3" />

# Layered Lies API — Crypto Hashing CTF

A small web API CTF challenge demonstrating why multiple salts can still be weak
when one of them is predictable.

## Challenge Story

The `/hash` endpoint returns a SHA-1 hash of a secret flag. The server claims
to be secure because it uses:

- A per-user salt
- A global salt
- A time-based salt

Your job is to reconstruct the salts and recover the flag.

## Running the Challenge

### Local (no Docker)

```bash
pip install -r requirements.txt
python app.py
