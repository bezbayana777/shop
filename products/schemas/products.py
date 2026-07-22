from pydantic import BaseModel, Field

class PaginationParams(BaseModel):
    page: int = Field(1, ge=1, description="Номер страницы (начиная с 1)")
    size: int = Field(10, ge=1, le=100, description="Количество элементов на странице (макс. 100)")

    @property
    def offset(self) -> int:
        return (self.page - 1) * self.size

    