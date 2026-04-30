from fastapi import FastAPI

app = FastAPI()

@app.get("/api/example")
def read_example():
    return {"message": "This is an example endpoint."}