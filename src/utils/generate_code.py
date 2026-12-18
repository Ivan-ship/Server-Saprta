import secrets

def generated_code() -> int:
    return f"{secrets.randbelow(1_000_000):06d}"