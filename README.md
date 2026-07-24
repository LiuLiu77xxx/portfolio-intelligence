# 🚀 Portfolio Intelligence Platform

An AI-powered investment portfolio intelligence platform for venture capital and private equity firms.

The platform automatically collects enterprise news from WeChat Official Accounts and public web sources, classifies information by portfolio company, summarizes key updates using AI, and generates weekly reports for internal teams and investors.

---

## ✨ Features

### Current

- ✅ Company Management
- ✅ Source Management
- ✅ SQLite Database
- ✅ SQLAlchemy ORM
- ✅ CSV-based Configuration
- ✅ Git Version Control

### In Development

- 🚧 WeRSS Integration
- 🚧 RSS Parser
- 🚧 Article Database
- 🚧 Incremental Synchronization
- 🚧 AI Classification
- 🚧 AI Summarization
- 🚧 Weekly Report Generator
- 🚧 Enterprise WeCom Notification

---

# System Architecture

                Companies.csv
                       │
                Sources.csv
                       │
              ┌────────┴────────┐
              │                 │
         WeRSS Collector    Web Search
              │                 │
              └────────┬────────┘
                       │
                 Article Database
                       │
                 AI Processing
                       │
         ┌─────────────┴─────────────┐
         │                           │
   Weekly Report              Monthly Report
         │                           │
         └─────────────┬─────────────┘
                       │
                Enterprise WeCom

---

## 📁 Project Structure

portfolio-intelligence/

├── config/
│   ├── companies.csv
│   ├── sources.csv
│   └── settings.yaml
│
├── data/
│   ├── database.db
│   ├── raw/
│   ├── processed/
│   └── reports/
│
├── docs/
│
├── src/
│   ├── ai/
│   ├── classifier/
│   ├── collector/
│   ├── database/
│   ├── notifier/
│   ├── parser/
│   ├── report/
│   ├── search/
│   └── utils/
│
└── tests/

---

## 🚀 Quick Start

### Clone Repository

```bash
git clone https://github.com/LiuLiu77xxx/portfolio-intelligence.git
cd portfolio-intelligence
```

### Install Dependencies

```bash
uv sync
```

### Initialize Database

```bash
uv run python -m src.database.init_db
```

### Import Companies

```bash
uv run python -m src.database.seed_companies
```

### Import Sources

```bash
uv run python -m src.database.seed_sources
```

---

## 📊 Current Data

### Portfolio Companies

- 17 Companies

### Sources

- Company Official Accounts
- Industry Official Accounts
- Media Official Accounts

---

## 🗺️ Roadmap

### v0.1.0 Foundation ✅

- Project initialization
- Database
- Company management
- Source management

### v0.2.0

- WeRSS Integration
- RSS Parsing
- Article Storage

### v0.3.0

- AI Classification
- AI Summarization

### v0.4.0

- Web Search
- Cross-source Fusion

### v0.5.0

- Weekly Report
- Word Export
- Enterprise WeCom Email

### v1.0.0

Production Ready

---

## 📄 License

MIT License