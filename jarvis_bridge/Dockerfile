
FROM python:3.12-alpine

WORKDIR /app
COPY server.py /server.py
COPY intelligence.py /intelligence.py
COPY memory.py /memory.py
COPY run.sh /run.sh
RUN chmod +x /run.sh

CMD ["/run.sh"]
