from fastapi import FastAPI


from infrastructure.config.settings import Settings

from infrastructure.controllers.vector_controller import vectorizer_router

settings = Settings()
print(settings.DB_NAME)

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(router=vectorizer_router)
