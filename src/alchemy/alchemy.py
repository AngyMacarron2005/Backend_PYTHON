from __future__ import annotations

import enum
import uuid
from datetime import datetime

from sqlalchemy import (
    String, Integer, Boolean, DateTime, Text,
    Enum as SAEnum, ForeignKey, UniqueConstraint, Index
)
from sqlalchemy.dialects.mysql import JSON
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


# ---------------------------
# Base
# ---------------------------
class Base(DeclarativeBase):
    pass


def gen_uuid() -> str:
    return str(uuid.uuid4())


# ---------------------------
# Enums
# ---------------------------
class Role(str, enum.Enum):
    ADMIN = "ADMIN"
    PROGRAMMER = "PROGRAMMER"
    USER = "USER"


class ProjectSection(str, enum.Enum):
    ACADEMIC = "ACADEMIC"
    WORK = "WORK"


class ParticipationType(str, enum.Enum):
    FRONTEND = "FRONTEND"
    BACKEND = "BACKEND"
    DATABASE = "DATABASE"
    FULLSTACK = "FULLSTACK"
    OTHER = "OTHER"


class Weekday(str, enum.Enum):
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"
    SUN = "SUN"


class BookingStatus(str, enum.Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"


# ---------------------------
# Models
# ---------------------------
class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=gen_uuid)
    firebase_uid: Mapped[str] = mapped_column(String(191), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(191), nullable=False)
    display_name: Mapped[str] = mapped_column(String(191), nullable=False)
    picture: Mapped[str | None] = mapped_column(String(512), nullable=True)

    role: Mapped[Role] = mapped_column(SAEnum(Role), nullable=False, default=Role.USER)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    # 1:1 (nullable)
    profile: Mapped["ProgrammerProfile | None"] = relationship(
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )

    # 1:N social links
    social_links: Mapped[list["SocialLink"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # notifications (direct to user)
    notifications: Mapped[list["Notification"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # bookingsSent in prisma: requester
    bookings_sent: Mapped[list["Booking"]] = relationship(
        back_populates="requester",
        cascade="all, delete-orphan",
        foreign_keys="Booking.requester_id",
    )


class ProgrammerProfile(Base):
    __tablename__ = "programmer_profiles"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=gen_uuid)

    user_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )

    name: Mapped[str] = mapped_column(String(191), nullable=False)
    specialty: Mapped[str | None] = mapped_column(String(191), nullable=True)
    bio: Mapped[str | None] = mapped_column(Text, nullable=True)
    avatar_url: Mapped[str | None] = mapped_column(String(512), nullable=True)

    # { website?: string, email?: string, phone?: string }
    contact_links: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    user: Mapped["User"] = relationship(back_populates="profile")

    # 1:1 portfolio (nullable en prisma, pero portfolio.ownerId es unique -> 0/1)
    portfolio: Mapped["Portfolio | None"] = relationship(
        back_populates="owner",
        uselist=False,
        cascade="all, delete-orphan",
    )

    available: Mapped[list["ProgrammerAvailability"]] = relationship(
        back_populates="programmer",
        cascade="all, delete-orphan",
    )

    notifications: Mapped[list["Notification"]] = relationship(
        back_populates="profile",
        cascade="all, delete-orphan",
    )

    bookings: Mapped[list["Booking"]] = relationship(
        back_populates="programmer",
        cascade="all, delete-orphan",
        foreign_keys="Booking.programmer_id",
    )


class ProgrammerAvailability(Base):
    __tablename__ = "programmer_availability"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=gen_uuid)

    programmer_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("programmer_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )

    day: Mapped[Weekday] = mapped_column(SAEnum(Weekday), nullable=False)
    start_minutes: Mapped[int] = mapped_column(Integer, nullable=False)
    end_minutes: Mapped[int] = mapped_column(Integer, nullable=False)

    programmer: Mapped["ProgrammerProfile"] = relationship(back_populates="available")

    __table_args__ = (
        Index("ix_availability_programmer_day", "programmer_id", "day"),
    )


class SocialLink(Base):
    __tablename__ = "social_links"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=gen_uuid)

    user_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )

    provider: Mapped[str] = mapped_column(String(64), nullable=False)  # github/linkedin/etc
    url: Mapped[str] = mapped_column(String(512), nullable=False)
    label: Mapped[str | None] = mapped_column(String(191), nullable=True)
    order: Mapped[int | None] = mapped_column(Integer, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user: Mapped["User"] = relationship(back_populates="social_links")


class Portfolio(Base):
    __tablename__ = "portfolios"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=gen_uuid)

    # en prisma: ownerId unique (ProgrammerProfile.id)
    owner_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("programmer_profiles.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )

    title: Mapped[str] = mapped_column(String(191), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # estructura libre / orden de secciones
    sections: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    owner: Mapped["ProgrammerProfile"] = relationship(back_populates="portfolio")
    projects: Mapped[list["Project"]] = relationship(
        back_populates="portfolio",
        cascade="all, delete-orphan",
    )


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=gen_uuid)

    portfolio_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("portfolios.id", ondelete="CASCADE"),
        nullable=False,
    )

    title: Mapped[str] = mapped_column(String(191), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)

    section: Mapped[ProjectSection] = mapped_column(
        SAEnum(ProjectSection),
        nullable=False,
        default=ProjectSection.ACADEMIC,
    )

    participation: Mapped[ParticipationType] = mapped_column(SAEnum(ParticipationType), nullable=False)

    # en prisma: String[] -> aquí JSON list
    technologies: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    images: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)

    repository_url: Mapped[str | None] = mapped_column(String(512), nullable=True)
    live_demo_url: Mapped[str | None] = mapped_column(String(512), nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    portfolio: Mapped["Portfolio"] = relationship(back_populates="projects")


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=gen_uuid)

    requester_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )

    programmer_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("programmer_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )

    date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    weekday: Mapped[Weekday] = mapped_column(SAEnum(Weekday), nullable=False)

    hour: Mapped[int] = mapped_column(Integer, nullable=False)
    duration_min: Mapped[int] = mapped_column(Integer, nullable=False)

    comment: Mapped[str | None] = mapped_column(Text, nullable=True)

    status: Mapped[BookingStatus] = mapped_column(
        SAEnum(BookingStatus),
        nullable=False,
        default=BookingStatus.PENDING,
    )

    response_message: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    requester: Mapped["User"] = relationship(
        back_populates="bookings_sent",
        foreign_keys=[requester_id],
    )

    programmer: Mapped["ProgrammerProfile"] = relationship(
        back_populates="bookings",
        foreign_keys=[programmer_id],
    )

    __table_args__ = (
        Index("ix_booking_programmer_date", "programmer_id", "date"),
        Index("ix_booking_requester_date", "requester_id", "date"),
    )


class Notification(Base):
    __tablename__ = "notifications"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=gen_uuid)

    # prisma: userId? or profileId? (alternativas)
    user_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )

    profile_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("programmer_profiles.id", ondelete="SET NULL"),
        nullable=True,
    )

    title: Mapped[str] = mapped_column(String(191), nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)

    # payload extra
    meta: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    read: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user: Mapped["User | None"] = relationship(back_populates="notifications")
    profile: Mapped["ProgrammerProfile | None"] = relationship(back_populates="notifications")

    __table_args__ = (
        # opcional: asegurar que no sea "sin destinatario"
        # (esto es un check lógico, pero MySQL CHECK es limitado según versión;
        # lo normal es validarlo en la app)
        Index("ix_notification_user_created", "user_id", "created_at"),
        Index("ix_notification_profile_created", "profile_id", "created_at"),
    )