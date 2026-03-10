# Reward Decision Service

## Overview
This project implements a low-latency reward decision microservice using FastAPI.  
It supports config-driven policies, idempotent requests, persona-based rewards, and daily CAC cap enforcement.

## API Endpoint
**POST/reward/decide**

## Example Request:

{
 "txn_id": "TX100",
 "user_id": "U1",
 "merchant_id": "M1",
 "amount": 200,
 "txn_type": "PAYMENT",
 "ts": "2026-03-10"
}

## Example Response:
{
  "decision_id": "e7b3c1f6-1234-4d89-9b23-abcdef123456",
  "policy_version": "v1",
  "reward_type": "XP",
  "reward_value": 0,
  "xp": 300,
  "reason_codes": ["POLICY_APPLIED"],
  "meta": {
    "persona": "NEW"
  }
}


## Setup Instructions

1.Clone the repository:

git clone https://github.com/grgeethu96/reward_decision_service

2.Go to project folder:

    cd reward-service

3.Install dependencies:

    pip install -r requirements.txt

4.Run the server:

    uvicorn app.main:app --reload

5.Open API docs in browser:

    http://127.0.0.1:8000/docs


## Running Tests
*Run unit tests using pytest:
    pytest

## Load Testing
Run the load test script:

    python load_test/load_test.py

## Approximate performance:
    Throughput: ~300 requests/sec locally
    p95 latency: ~120ms
    p99 latency: ~180ms

## Assumptions
Redis replaced with in-memory cache for simplicity
Persona data mocked using local dictionary
Policy rules loaded from YAML configuration

## Architecture
Client
   ↓
FastAPI Service
   ↓
Reward Logic
   ↓
Cache Layer
   ↓
Config Policy

