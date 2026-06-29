from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime

from sqlalchemy.orm import relationship

from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String, unique=True, nullable=False, index=True)

    hashed_password = Column(String, nullable=False)

    full_name = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    projects = relationship("Project", back_populates="owner", cascade="all, delete")

    assigned_tasks = relationship("Task", back_populates="assignee")
