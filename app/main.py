from fastapi import FastAPI

app = FastAPI(title="AI Allergen Labelling API")


@app.get("/health")
def health():
    return {"status": "ok"}