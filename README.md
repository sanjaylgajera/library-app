# Neighborhood Library Service

## Overview

This application manages library members, books, and borrowing operations.
It is designed as a simple, production-style REST service with a React UI.

## Features

- Create and update members and books
- Borrow and return books
- Prevent borrowing unavailable books
- Query borrowed books per member
- Unit tested borrowing flow
- One-command local startup

## Tech Stack

- Backend: FastAPI (Python)
- Database: PostgreSQL
- Frontend: React (Next.js)
- Infrastructure: Docker Compose

## Setup & Run

```bash
docker compose up --build
```
