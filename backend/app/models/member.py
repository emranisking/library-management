from datetime import datetime, timezone

from app.extensions import db


def _utcnow():
    return datetime.now(timezone.utc)


class Members(db.Model):
    __tablename__ = "members"

    member_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=True)
    phone = db.Column(db.String(32), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=_utcnow)

    MAX_ACTIVE_LOANS = 2

    def borrowed_count(self):
        from app.models.book import Book
        return (
            db.session.query(Book)
            .filter(Book.is_borrowed.is_(True), Book.borrower_name == self.name)
            .count()
        )

    def can_borrow(self):
        return self.borrowed_count() < self.MAX_ACTIVE_LOANS

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "phone": self.phone,
            "borrowed_count": self.borrowed_count(),
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def __repr__(self):
        return f"<Members {self.member_id} {self.name!r}>"