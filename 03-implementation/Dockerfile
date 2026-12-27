FROM python:3.12-alpine3.23

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /app

# Keep only runtime libraries used by this HTTP demo; remove the unused SQLite extension.
RUN apk upgrade --no-cache \
    && apk del --no-network .python-rundeps \
    && apk add --no-cache libcrypto3 libssl3 zlib \
    && rm -f /usr/local/lib/python3.12/lib-dynload/_sqlite3*.so \
    && python -c "import http.server, json, urllib.request" \
    && addgroup -S -g 10001 app \
    && adduser -S -u 10001 -G app -H app

COPY --chown=app:app app.py /app/app.py

USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=2)"]
CMD ["python", "/app/app.py"]
