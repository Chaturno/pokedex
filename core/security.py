from fastapi import FastAPI, HTTPException, Header
TOKEN = "ENSEA2026"

def verify_token(authorization: str = Header(None)):
    if authorization != f"Bearer {TOKEN}":
        accord_securite = 0
        raise HTTPException(status_code=401, detail="Token invalide")
    accord_securite = 1
    return accord_securite