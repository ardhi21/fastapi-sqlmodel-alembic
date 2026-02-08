from fastapi import Query

def standard_params(limit: int = Query(default=10, gt=5), offset: int = Query(default=None)):
    return {"limit": limit, "offset": offset}
