# KIPE – Kenya Irrigation Design & Procurement Engine

## Overview
KIPE helps Kenyan farmers design efficient irrigation systems, calculate water requirements, size pumps and pipes, and procure equipment from local suppliers – all for free.

## Features
- Crop water requirement (FAO-56) using real-time weather data
- Hydraulic network solver (EPANET)
- Pump sizing and selection from Kenyan supplier database
- Interactive map for field location
- Cost estimation with live prices
- Mobile-friendly and installable as PWA

## Quick Start

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database URL
flask db upgrade
flask run