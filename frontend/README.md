# Multi-Environment Flask & Docker Application

A containerized multi-environment web application built with **Flask**, **MongoDB**, and **Docker Compose**, separating **Development** and **Production** backends alongside a unified **Frontend Dashboard**.

## Project Structure

```text
multienv/
├── docker-compose.yml
├── .gitignore
├── README.md
├── backend/
│   ├── dev/
│   │   ├── app.py
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   └── .env
│   └── prod/
│       ├── app.py
│       ├── requirements.txt
│       ├── Dockerfile
│       └── .env
└── frontend/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    └── .env
```

## Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd multienv-flask-docker
   ```

2. **Configure Environment Variables:**
   Create `.env` files in `backend/dev/`, `backend/prod/`, and `frontend/`:
   * `backend/dev/.env`: `PORT=3001`, `MONGO_URI=mongodb://mongo:27017/dev_db`, `API_KEY=your_dev_key`
   * `backend/prod/.env`: `PORT=3002`, `MONGO_URI=mongodb://mongo:27017/prod_db`, `API_KEY=your_prod_key`
   * `frontend/.env`: `PORT=3000`, `DEV_API_URL=http://backend-dev:3001/dev`, `PROD_API_URL=http://backend-prod:3002/prod`, `DEV_API_KEY=your_dev_key`, `PROD_API_KEY=your_prod_key`

3. **Run with Docker Compose:**
   ```bash
   docker compose up -d --build
   ```

## Application Endpoints

* **Frontend Dashboard:** `http://localhost:3000/`
* **Development API:** `http://localhost:3001/dev` (Requires `X-API-Key` header)
* **Production API:** `http://localhost:3002/prod` (Requires `X-API-Key` header)

## Security Features

* `.env` files excluded from version control via `.gitignore`
* Isolated MongoDB databases (`dev_db` and `prod_db`) per environment
* API Key header authentication (`X-API-Key`) on backend endpoints
* HTTP security headers (`X-Content-Type-Options`, `X-Frame-Options`) enabled
