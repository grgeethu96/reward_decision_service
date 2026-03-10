from fastapi import FastAPI
from pydantic import BaseModel
import uuid
import yaml

from app.cache import get_idem, set_idem
from app.reward_logic import decide_reward_logic

with open("config/policy.yaml") as f:
    policy = yaml.safe_load(f)

app = FastAPI()


class Transaction(BaseModel):
    txn_id: str
    user_id: str
    merchant_id: str
    amount: float
    txn_type: str
    ts: str


@app.post("/reward/decide")
def decide_reward(txn: Transaction):

    key = f"idem:{txn.txn_id}:{txn.user_id}:{txn.merchant_id}"

    cached = get_idem(key)

    if cached:
        return cached

    result = decide_reward_logic(txn)

    response = {
        "decision_id": str(uuid.uuid4()),
        "policy_version": policy["policy_version"],
        "reward_type": result["reward_type"],
        "reward_value": result["reward_value"],
        "xp": result["xp"],
        "reason_codes": ["POLICY_APPLIED"],
        "meta": {
            "persona": result["persona"]
        }
    }

    set_idem(key, response)

    return response