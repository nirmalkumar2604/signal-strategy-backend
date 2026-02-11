from fastapi import Request, HTTPException, status

API_KEY = "secret-key"  # move to ENV later


async def auth_filter(request: Request, call_next):
    if request.url.path.startswith("/docs") or request.url.path.startswith("/openapi"):
        return await call_next(request)

    api_key = request.headers.get("X-API-KEY")
    if api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )

    return await call_next(request)