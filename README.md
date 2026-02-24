# Automation Platform

An automation system designed to eliminate repetitive manual
operations through event-driven processing and workflow orchestration.

## Purpose

This platform demonstrates how operational workflows can be transformed into:

- Automated ingestion pipelines
- Validated structured processing
- Persistent audit trails
- Scalable background workers

## Architecture Overview

| Layer | Technology |
|------|------------|
Ingestion Workers | Python |
Workflow Engine | NestJS (Planned) |
Database | PostgreSQL |
Queue | Redis |
Containerisation | Docker |

## Project Structure

apps/ → Automation services  
libs/ → Shared infrastructure code  
infra/ → Deployment configuration  
docs/ → Architecture & design material  

## Use Case

Designed to remove manual administrative handling of documents and replace it
with deterministic, observable automation.

## Running the Ingestion Worker

Install dependencies:

pip install -r apps/ingestion_worker/requirements.txt

Set environment variables:

export DB_URL=postgresql://admin:admin@localhost:5432/automation

Start worker:

python apps/ingestion_worker/main.py

## Running Infrastructure

Start database and cache:

docker compose -f infra/docker/docker-compose.yml up -d

Verify services:

docker ps

## Configure Environment

cp .env.example .env
export $(cat .env | xargs)

## Start Worker

pip install -r apps/ingestion_worker/requirements.txt
python apps/ingestion_worker/main.py