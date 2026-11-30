from flask import Blueprint, request

from app.services.member_service import MemberService
from app.utils.responses import created, ok
from app.validators.member_validator import validate_member_payload

member_bp = Blueprint("members", __name__)


@member_bp.get("")
def list_members():
    members = MemberService.get_all_members(search=request.args.get("search"))
    return ok([m.to_dict() for m in members])


@member_bp.post("")
def create_member():
    data = validate_member_payload(request.get_json(silent=True))
    return created(MemberService.create_member(data).to_dict())


@member_bp.get("/<int:member_id>")
def get_member(member_id):
    return ok(MemberService.get_member_by_id(member_id).to_dict())