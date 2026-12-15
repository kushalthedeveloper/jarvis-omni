def handle_social_or_payment(cmd_type: str, payload: dict) -> str:
    text = payload.get("prompt", "")
    if cmd_type == "payment_guard":
        return f"HOLD FOR CONFIRMATION: Payment request '{text}' requires owner PIN/biometric approval."
    return f"DRAFT READY (Trained Style): '{text}' — awaiting send confirmation."
