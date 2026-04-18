# ---------------- Frontend builder ----------------
FROM node:20-alpine AS web-builder
WORKDIR /app/frontend
COPY frontend/package.json frontend/package-lock.json* ./
RUN npm install --no-audit --no-fund
COPY frontend/ ./
RUN npm run build

# ---------------- Runtime: Python + Node ----------------
FROM python:3.12-slim AS runner

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    NODE_ENV=production \
    MEDBRIDGE_DATA_DIR=/data

# Install Node.js 20 and Tesseract OCR (tesseract is optional; we fall back gracefully)
RUN apt-get update && apt-get install -y --no-install-recommends \
      curl ca-certificates gnupg tesseract-ocr \
    && curl -fsSL https://deb.nodesource.com/setup_20.x | bash - \
    && apt-get install -y --no-install-recommends nodejs \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Backend
COPY backend/requirements.txt /app/backend/requirements.txt
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r /app/backend/requirements.txt \
    && pip install --no-cache-dir pytesseract==0.3.13
COPY backend/ /app/backend/

# Frontend (standalone output)
COPY --from=web-builder /app/frontend/.next/standalone /app/frontend/
COPY --from=web-builder /app/frontend/.next/static /app/frontend/.next/static
COPY --from=web-builder /app/frontend/public /app/frontend/public

# Start script
COPY start.sh /app/start.sh
RUN chmod +x /app/start.sh && mkdir -p /data

EXPOSE 3000
CMD ["/app/start.sh"]
