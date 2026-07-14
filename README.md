# Virtuopia

Virtuopia is a full-stack marketplace MVP where virtual assistants create professional profiles, clients register businesses and publish jobs, and platform administrators manage contracts and payment releases.

## Included

- React + Vite frontend
- FastAPI REST API
- PostgreSQL database
- Docker Compose development environment
- JWT authentication and role-based access (`va`, `client`, `admin`)
- VA and business profiles
- Job marketplace and applications
- Contracts
- Internal payment ledger with platform fee and VA payout calculation
- Admin dashboard and payment status management

> The payment module is an internal ledger for an MVP. Do not accept live money until a regulated payment provider and proper webhook verification are implemented.

## Run with Docker

1. Copy the environment file:

```bash
cp .env.example .env
```

2. Start all services:

```bash
docker compose up --build
```

3. Open:

- Frontend: http://localhost:5173
- API docs: http://localhost:8000/docs
- API health: http://localhost:8000/health

## Default admin

The default values are defined in `.env.example`:

- Email: `admin@virtuopia.test`
- Password: `Admin123!`

Change these values before deployment.

## Local development without Docker

### API

```bash
cd api
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Main workflow

1. A VA registers and completes a skills/rate profile.
2. A client registers and completes a business profile.
3. The client publishes a job.
4. The VA applies with a proposed rate.
5. The client accepts an application and creates a contract.
6. The client creates a funding record.
7. An admin marks the funding as received and later releases the VA payout.

## Production checklist

- Replace `SECRET_KEY` with a long random secret.
- Use HTTPS and secure cookies or a hardened token strategy.
- Add Alembic migrations instead of automatic table creation.
- Connect a real payment provider and verify signed webhooks.
- Add email verification, password reset, 2FA for admins, audit logs, dispute handling, KYC/KYB, invoices, and tax/compliance workflows.
- Store files in object storage rather than the application container.
- Add automated tests and a CI/CD pipeline.
