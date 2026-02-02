from fastapi import Header, HTTPException

def verify_api_key(x_api_key: str = Header(None)):
    """
    Simple API key validation (can be extended later)
    """
    if x_api_key != "SECRET_API_KEY":
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API Key"
        )
