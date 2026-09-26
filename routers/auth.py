from fastapi import APIRouter

from core.auth import supa

try:
    from icecream import ic
except ImportError:
    ic = lambda *a: None if not a else (a[0] if len(a) == 1 else a)

router = APIRouter()


@router.post("/signup")
def signup():
    # wip
    pass


@router.get("/signout")
def signout():
    # wip
    pass
