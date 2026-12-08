from app.extensions import db
from datetime import datetime, timezone


class TaskAssignment(db.Model):
    __tablename__ = "task_assignments"

    __table_args__ = (
        db.UniqueConstraint(
            "task_id",
            "member_id",
            name="unique_task_member"
        ),
    )

    assign_id = db.Column(
        db.Integer,
        primary_key=True
    )

    task_id = db.Column(
        db.Integer,
        db.ForeignKey("tasks.task_id"),
        nullable=False
    )

    member_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    assigned_at = db.Column(
        db.DateTime,
        default=datetime.now(timezone.utc),
        nullable=False
    )
