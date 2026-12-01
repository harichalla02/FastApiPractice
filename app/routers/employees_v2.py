from fastapi import APIRouter

router = APIRouter(prefix="/employees", tags=['Employees V2'])

@router.get("")
def get_All():
    return {'message' : "Version 2"}