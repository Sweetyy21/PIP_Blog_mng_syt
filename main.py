from fastapi import FastAPI
from db.database import Base,engine
from routers import blog

app = FastAPI(
    title="Blog Management System"
)

Base.metadata.create_all(bind=engine)
app.include_router(blog.router)

@app.get("/")
def root():
    return {
        "message" : "Welcome to Blog Management System",
        "status" : "App is running..."
    }