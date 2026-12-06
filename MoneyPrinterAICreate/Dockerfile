FROM python:3.10-slim-bookworm

WORKDIR /MoneyPrinterTurbo

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    IMAGEIO_FFMPEG_EXE=/usr/bin/ffmpeg

RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg imagemagick libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Preserve MoviePy's existing ImageMagick text-file rendering support.
RUN sed -i '/<policy domain="path" rights="none" pattern="@\*"/d' /etc/ImageMagick-6/policy.xml

COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt && python -m pip check

COPY main.py config.example.toml ./
COPY app/ app/
COPY resource/ resource/
COPY webui/ webui/

EXPOSE 8501 8080
CMD ["streamlit", "run", "webui/Main.py", "--server.address=0.0.0.0", "--server.headless=true", "--browser.gatherUsageStats=false"]
