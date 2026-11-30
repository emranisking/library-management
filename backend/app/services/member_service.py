from sqlalchemy import or_
from sqlalchemy.exc import SQLAlchemyError

from app.errors.exceptions import ConflictError, NotFoundError
from app.extensions import db
from app.models.member import Members


def _commit():
    try:
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        raise


class MemberService:
    """All member business rules and database operations."""

    @staticmethod
    def get_all_members(search=None):
        query = Members.query
        if search and search.strip():
            term = f"%{search.strip()}%"
            query = query.filter(
                or_(Members.name.ilike(term), Members.phone.ilike(term))
            )
        return query.order_by(Members.member_id.asc()).all()

    @staticmethod
    def get_member_by_id(member_id):
        member = db.session.get(Members, member_id)
        if member is None:
            raise NotFoundError("Member not found")
        return member

    @staticmethod
    def create_member(data):
        member = Members(name=data["name"], phone=data.get("phone"))
        db.session.add(member)
        _commit()
        return member

    @staticmethod
    def ensure_can_borrow(member):
        if not member.can_borrow():
            raise ConflictError(
                f"Member cannot borrow more than {Members.MAX_ACTIVE_LOANS} "
                "books at the same time"
            )