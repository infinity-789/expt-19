FROM python:3.10-alpine

WORKDIR /expt-19

COPY . .

EXPOSE 5020

CMD ["python", "app.py"]
