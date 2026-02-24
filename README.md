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