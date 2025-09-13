from fastapi import FastAPI
from apis import category_apis, product_apis
from db.base import Base, engine
import uvicorn


app = FastAPI()

Base.metadata.create_all(engine)


app.include_router(category_apis.router)
app.include_router(product_apis.router)


if __name__ == "__main__":
    uvicorn.run(app, port=8003)

