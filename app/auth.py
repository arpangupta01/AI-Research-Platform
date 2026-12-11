from fastapi import Request,HTTPException


async def require_api_key(request:Request)->None:
    config=request.app.state.config
    if not config.api_key:
        return # auth is disabled if no api key is set
    api_key = request.headers.get("X-API-Key")
    if api_key != config.api_key:
        raise HTTPException(status_code=401, detail="Invalid API Key")