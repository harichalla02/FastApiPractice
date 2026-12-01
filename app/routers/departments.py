from fastapi import APIRouter

router = APIRouter(prefix='/departments', tags=['Departments'])

@router.get("")
def get_All():
    return {'message' : "All departments data"}

@router.get("/{id}")
def get_By_ID(id:int):
    return {'department_id' : id}