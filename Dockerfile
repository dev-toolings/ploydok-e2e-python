FROM python:3.13-slim
WORKDIR /app
COPY catalog.py .
USER 65532:65532
EXPOSE 8080
CMD ["python", "-IBu", "catalog.py"]
