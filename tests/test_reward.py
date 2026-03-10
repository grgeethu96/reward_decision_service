from app.reward_logic import decide_reward_logic

class DummyTxn:
    user_id = "U1"
    amount = 100
    ts = "2026-03-10"


def test_reward_logic():

    txn = DummyTxn()

    result = decide_reward_logic(txn)

    assert result["xp"] > 0