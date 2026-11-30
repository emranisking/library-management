from app.errors.exceptions import ValidationError


def _require_object(payload):
    if not isinstance(payload, dict):
        raise ValidationError("Request body must be a JSON object")
    return payload


def _required_string(payload, field, label):
    value = payload.get(field)
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValidationError(f"{label} is required")
    if not isinstance(value, str):
        raise ValidationError(f"{label} must be a string")
    return value.strip()


def validate_member_payload(payload):
    payload = _require_object(payload)
    name = _required_string(payload, "name", "Name")

    phone = payload.get("phone")
    if phone is not None and phone != "":
        if isinstance(phone, bool) or not isinstance(phone, (str, int)):
            raise ValidationError("Phone must be a string")
        phone = str(phone).strip() or None
    else:
        phone = None

    return {"name": name, "phone": phone}