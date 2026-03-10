import yaml
from app.persona import get_persona
from app.cache import get_cac, add_cac

with open("config/policy.yaml") as f:
    policy = yaml.safe_load(f)


def decide_reward_logic(txn):

    persona = get_persona(txn.user_id)

    multiplier = policy["persona_multipliers"][persona]

    xp = min(
        txn.amount * policy["xp_per_rupee"] * multiplier,
        policy["max_xp_per_txn"]
    )

    today = txn.ts
    cap = policy["daily_cac_cap"][persona]

    current_cac = get_cac(txn.user_id, today)

    reward_type = "XP"
    reward_value = 0

    if current_cac < cap:

        reward_type = "CHECKOUT"

        reward_value = int(txn.amount * 0.05)

        add_cac(txn.user_id, today, reward_value)

    return {
        "persona": persona,
        "reward_type": reward_type,
        "reward_value": reward_value,
        "xp": int(xp)
    }
