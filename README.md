# Portfolio Intelligence System

An AI-powered investment intelligence platform for portfolio management.

---

## Project Vision

This project aims to build an end-to-end investment intelligence system for portfolio companies.

Instead of reading dozens of WeChat Official Account articles every day, the system automatically:

- Collects information from WeChat Official Accounts
- Collects industry news and company news
- Organizes all information by company
- Generates AI summaries
- Builds a company timeline
- Produces weekly, monthly and quarterly reports
- Sends reports to Enterprise WeChat

---

## Architecture

```
WeRSS
        │
        ▼
 RSS Collector
        │
        ▼
 Database
        │
        ▼
 Company Classifier
        │
        ▼
 AI Analysis
        │
        ▼
 Company Timeline
        │
        ▼
 Report Generator
        │
        ▼
 Enterprise WeChat
```

---

## Roadmap

### Sprint 1

- [x] Deploy WeRSS
- [ ] Build Company Registry
- [ ] Build SQLite Database
- [ ] RSS Collector

### Sprint 2

- [ ] Company Classification
- [ ] AI Summary
- [ ] Event Extraction

### Sprint 3

- [ ] Web Search
- [ ] Information Deduplication

### Sprint 4

- [ ] Monthly Report
- [ ] Quarterly Report
- [ ] Enterprise WeChat Integration

---

## Project Status

Current Version:

V0.1

Status:

Under Development 🚧