FROM python:3.12-slim AS builder
WORKDIR /app
COPY calculator.py build.py ./
RUN python build.py

FROM nginx:alpine
COPY --from=builder /app/dist/ /usr/share/nginx/html/
EXPOSE 80
