from app.exceptions.category_not_found import CategoryNotFound
from app.repositories.categories import CategoryRepository
from app.schemas.categories import (
    CategoryCreateSchema,
    CategorySchema,
    CategoryUpdateSchema,
)
from sqlalchemy.orm import Session


class CategoryService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.category_repository = CategoryRepository(db)

    def get_categories(self) -> list[CategorySchema]:
        categories_orm = self.category_repository.get_all_categories()
        return [CategorySchema.model_validate(category) for category in categories_orm]

    def add_category(self, category_create: CategoryCreateSchema) -> CategorySchema:
        category_orm = self.category_repository.create_category(
            name=category_create.name
        )
        self.db.commit()
        return CategorySchema.model_validate(category_orm)

    def update_category(
        self, category_id: str, category_update: CategoryUpdateSchema
    ) -> CategorySchema:
        category_for_update = self.category_repository.get_category_by_id(category_id)
        if category_for_update is None:
            raise CategoryNotFound(f"Категория с {category_id} не найдена")

        category_for_update.name = category_update.name
        self.db.commit()
        return CategorySchema.model_validate(category_for_update)

    def delete_category(self, category_id: str) -> None:
        category_for_delete = self.category_repository.get_category_by_id(category_id)
        if category_for_delete is None:
            raise CategoryNotFound(f"Категория с {category_id} не найдена")

        self.category_repository.delete_category(category_for_delete)
        self.db.commit()
