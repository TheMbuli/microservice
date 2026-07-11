from fastapi import FastAPI

app = FastAPI()

@app.post("/pay")
def process_payment(amount: float):
    return {"message": f"Payment of {amount} processed successfully"}