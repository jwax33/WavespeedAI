# WaveSpeed Studio

A desktop-style web application for generating AI videos using the WaveSpeed API.

## Features

- Image → Video generation
- Prompt history
- Download management
- Local output library
- Multiple model support (planned)

---

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Configure

Create a `.env` file:

```text
WAVESPEED_API_KEY=your_api_key_here
```

---

## Run

```bash
uvicorn app:app --reload
```

Open:

http://127.0.0.1:8000
