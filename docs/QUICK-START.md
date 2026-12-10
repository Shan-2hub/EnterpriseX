# Windows quick start
1. Extract the ZIP to a short path such as `C:\Projects\EnterpriseX`.
2. Open PowerShell in the extracted folder.
3. Ensure Docker Desktop is running.
4. Run `docker compose up --build -d`.
5. Wait for containers to become healthy: `docker compose ps`.
6. Open `http://localhost:3020` and choose **Sign up**.
7. Use an organization name, full name, email and password (minimum 10 characters).
8. Open `http://localhost:4020/api-docs` for Express API documentation and `http://localhost:8020/docs` for FastAPI.
9. Stop services with `docker compose down`. Persistent DB data remains in the named volume. To remove all local data, use `docker compose down -v` (destructive).

The included `.env` contains newly generated local-only credentials. Keep it private, rotate before sharing/deployment, and never commit it to Git. The `.env.example` documents required configuration without real credentials.
