from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware

app= FastAPI(
    title="Issue Tracker API"
)
app.middleware("http")(timing_middleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"])
@app.get("/api/v1health")
def health_check():
    return {"status": "ok"}


app.include_router(issues_router)
# items=[
#     {"id":1, "Name":"Item one"},
#     {"id":2, "Name":"Item two"},
#     {"id":3, "Name":"Item three"}
# ]


# @app.get("/health")
# def health_check():
#     return {"Status":"Okay"}
# @app.get("/items")
# def get_items():
#     return items 


# @app.get("/items/{item_id}")
# def get_item(item_id:int):
#     for item in items:
#         if item["id"]==item_id:
#             return item
#         return {"error": "Item not found."}

# @app.post("/items")
# def create_items(item:dict):
#     items.append(item)
#     return item
