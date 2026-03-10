personas = {
    "U1": "NEW",
    "U2": "RETURNING",
    "U3": "POWER"
}

def get_persona(user_id):
    return personas.get(user_id, "RETURNING")

