import asyncio
import httpx
import time

URL = "http://127.0.0.1:8000/reward/decide"

payload = {
    "txn_id": "TX100",
    "user_id": "U1",
    "merchant_id": "M1",
    "amount": 200,
    "txn_type": "PAYMENT",
    "ts": "2026-03-10"
}

TOTAL_REQUESTS = 300

async def send_request(client):
    response = await client.post(URL, json=payload)
    return response.status_code

async def run_load_test():
    start = time.time()

    limits = httpx.Limits(max_connections=1000, max_keepalive_connections=1000)

    async with httpx.AsyncClient(limits=limits) as client:
        tasks = [send_request(client) for _ in range(TOTAL_REQUESTS)]
        results = await asyncio.gather(*tasks)

    end = time.time()

    success = results.count(200)
    failed = TOTAL_REQUESTS - success
    duration = end - start
    rps = TOTAL_REQUESTS / duration

    print("\nLoad Test Results")
    print("--------------------")
    print(f"Total Requests: {TOTAL_REQUESTS}")
    print(f"Successful: {success}")
    print(f"Failed: {failed}")
    print(f"Time Taken: {duration:.2f} seconds")
    print(f"Requests per second: {rps:.2f}")

asyncio.run(run_load_test())