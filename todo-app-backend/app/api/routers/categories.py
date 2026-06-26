from app.api.dependencies import get_category_service
from app.exceptions.category_not_found import CategoryNotFound
from app.schemas.categories import (
    CategoryCreateSchema,
    CategorySchema,
    CategoryUpdateSchema,
)
from app.services.categories import CategoryService
from fastapi import APIRouter, Depends, HTTPException, status

router = APIRouter(prefix="/categories")


@router.get("", tags=["categories"])
def get_categories(
    category_service: CategoryService = Depends(get_category_service),
) -> list[CategorySchema]:
    return category_service.get_categories()


@router.post("", tags=["categories"], status_code=status.HTTP_201_CREATED)
def add_category(
    payload: CategoryCreateSchema,
    category_service: CategoryService = Depends(get_category_service),
) -> CategorySchema:
    return category_service.add_category(category_create=payload)


@router.patch("/{category_id}", tags=["categories"])
def update_category(
    category_id: str,
    payload: CategoryUpdateSchema,
    category_service: CategoryService = Depends(get_category_service),
) -> CategorySchema:
    try:
        return category_service.update_category(
            category_id=category_id, category_update=payload
        )
    except CategoryNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )


@router.delete(
    "/{category_id}",
    tags=["categories"],
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_category(
    category_id: str, category_service: CategoryService = Depends(get_category_service)
):
    try:
        category_service.delete_category(category_id=category_id)
    except CategoryNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Category not found"
        )
