from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from utils import client
from config import RAZORPAY_KEY_ID

app = FastAPI()

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Razorpay Payment Simulation Running"}

@app.post("/create-order")
async def create_order(request: Request):
    data = await request.json()
    amount = int(data.get("amount", 1))

    # Convert to paise (Razorpay requirement)
    order = client.order.create({
        "amount": amount * 100,
        "currency": "INR",
        "payment_capture": 1
    })

    return {
        "order_id": order["id"],
        "amount": amount,
        "key": RAZORPAY_KEY_ID
    }

@app.post("/verify-payment")
async def verify_payment(request: Request):
    data = await request.json()

    try:
        client.utility.verify_payment_signature(data)
        return {"status": "Payment Verified Successfully"}
    except:
        return {"status": "Payment Verification Failed"}
