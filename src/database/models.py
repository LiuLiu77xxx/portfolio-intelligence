from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Table,
    Text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """所有数据表的基类"""
    pass



# ==========================
# ArticleCompany
# ==========================

article_company = Table(
    "article_company",
    Base.metadata,

    Column(
        "article_id",
        ForeignKey("articles.article_id"),
        primary_key=True,
    ),

    Column(
        "company_id",
        ForeignKey("companies.company_id"),
        primary_key=True,
    ),
)


# =========================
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

    articles = relationship(
        "Article",
        secondary=article_company,
        back_populates="companies",
    )

    def __repr__(self):
        return (
            f"<Company("
            f"company_id='{self.company_id}', "
            f"short_name='{self.short_name}', "
            f"industry='{self.industry}'"
            f")>"
        )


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

    articles = relationship(
    "Article",
    back_populates="source",
    )

    def __repr__(self):
        return (
            f"<Source("
            f"source_id='{self.source_id}', "
            f"source_name='{self.source_name}'"
            f")>"
        )


# ==========================
# Article
# ==========================

class Article(Base):
    __tablename__ = "articles"

    # --------------------------
    # Primary Key
    # --------------------------

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    # --------------------------
    # Business ID
    # --------------------------

    article_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        index=True,
    )

    # --------------------------
    # Source
    # --------------------------

    source_id: Mapped[str] = mapped_column(
        ForeignKey("sources.source_id"),
        index=True,
    )

    source = relationship(
        "Source",
        back_populates="articles",
    )

    companies = relationship(
        "Company",
        secondary=article_company,
        back_populates="articles",
    )

    # --------------------------
    # Article Information
    # --------------------------

    title: Mapped[str] = mapped_column(
        String(500),
    )

    content: Mapped[str] = mapped_column(
        Text,
    )

    author: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True,
    )

    url: Mapped[str] = mapped_column(
        String(1000),
        unique=True,
    )

    publish_time: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        index=True,
    )
    
    language: Mapped[str] = mapped_column(
        String(10),
        default="zh",
     )

    # --------------------------
    # Deduplication
    # --------------------------

    article_hash: Mapped[str] = mapped_column(
        String(64),
        unique=True,
        index=True,
    )

    # --------------------------
    # Pipeline Status
    # --------------------------

    status: Mapped[str] = mapped_column(
        String(20),
        default="new",
    )

    # --------------------------
    # Timestamp
    # --------------------------

    collected_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    def __repr__(self):
        return (
        f"<Article("
        f"article_id='{self.article_id}', "
        f"title='{self.title}', "
        f"source_id='{self.source_id}', "
        f"status='{self.status}'"
        f")>"
    )


# ==========================
# Mention
# ==========================

class Mention(Base):
    __tablename__ = "mentions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    article_id: Mapped[str] = mapped_column(
        ForeignKey("articles.article_id")
    )

    company_id: Mapped[str] = mapped_column(
        ForeignKey("companies.company_id")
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

