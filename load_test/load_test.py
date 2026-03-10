import asyncio
import httpx

URL = "http://127.0.0.1:8000/reward/decide"

payload = {
    "txn_id": "TX1",
    "user_id": "U1",
    "merchant_id": "M1",
    "amount": 200,
    "txn_type": "PAYMENT",
    "ts": "2026-03-10"
}

async def send():

    async with httpx.AsyncClient() as client:

        await client.post(URL, json=payload)


async def main():

    tasks = [send() for _ in range(300)]

    await asyncio.gather(*tasks)


asyncio.run(main())