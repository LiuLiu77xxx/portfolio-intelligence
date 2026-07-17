from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """所有数据表的基类"""
    pass


# ==========================
# Company
# ==========================

class Company(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    company_id: Mapped[str] = mapped_column(String(20),unique=True,)

    company_name: Mapped[str] = mapped_column(String(200), unique=True)

    short_name: Mapped[str] = mapped_column(String(100))

    aliases: Mapped[str | None] = mapped_column(Text)

    industry: Mapped[str | None] = mapped_column(String(100))

    invested: Mapped[bool] = mapped_column(Boolean)

    official_wechat: Mapped[str | None] = mapped_column(String(200))

    website: Mapped[str | None] = mapped_column(String(300))

    status: Mapped[str | None] = mapped_column(String(50))

    notes: Mapped[str | None] = mapped_column(Text)


# ==========================
# Source
# ==========================

class Source(Base):
    __tablename__ = "sources"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    source_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
    )

    source_name: Mapped[str] = mapped_column(
        String(200),
        unique=True,
    )

    category: Mapped[str] = mapped_column(
        String(50),
    )

    company_id: Mapped[str | None] = mapped_column(
    String(20),
    nullable=True,
     )

    rss_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    last_sync_at: Mapped[datetime | None] = mapped_column(
    DateTime,
    nullable=True,
     )

    enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    priority: Mapped[int] = mapped_column(
        Integer,
        default=3,
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )


# ==========================
# Article
# ==========================

class Article(Base):
    __tablename__ = "articles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    source_id: Mapped[int] = mapped_column(ForeignKey("sources.id"))

    title: Mapped[str] = mapped_column(String(500))

    content: Mapped[str] = mapped_column(Text)

    url: Mapped[str | None] = mapped_column(String(1000))

    published_at: Mapped[datetime | None] = mapped_column(DateTime)

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )


# ==========================
# Mention
# ==========================

class Mention(Base):
    __tablename__ = "mentions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    article_id: Mapped[int] = mapped_column(
        ForeignKey("articles.id")
    )

    company_id: Mapped[int] = mapped_column(
        ForeignKey("companies.id")
    )


# ==========================
# Event
# ==========================

class Event(Base):
    __tablename__ = "events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    article_id: Mapped[int] = mapped_column(
        ForeignKey("articles.id")
    )

    event_type: Mapped[str] = mapped_column(String(100))

    importance: Mapped[int] = mapped_column(default=1)

    summary: Mapped[str] = mapped_column(Text)

