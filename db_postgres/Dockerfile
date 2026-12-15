# Official PostgreSQL 17 image with the pgvector extension preinstalled.
FROM docker.io/pgvector/pgvector:pg17

# Any .sql file in this folder runs automatically on first start (empty data volume).
COPY init/ /docker-entrypoint-initdb.d/

EXPOSE 5432
