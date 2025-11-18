FROM python:3.13.9-slim
COPY . .
RUN pip3 install -r requirements.txt
CMD python main.py