FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY extract_ads.py transform_data.py run_pipeline.py ./

COPY config/apify_input.json ./config/apify_input.json

CMD ["python", "run_pipeline.py"]