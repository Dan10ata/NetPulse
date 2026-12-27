# NetPulse – Network Telemetry & Monitoring System

NetPulse is a client-server network monitoring application developed as a university coursework project for Data Transmission and Computer Communication.

## Overview

The system collects real-time system metrics from a Windows computer and transmits them to a Python FastAPI backend using HTTP and JSON.

The collected telemetry is made available through a REST API and visualized using a web dashboard built with Lovable.

## Architecture

- **Client:** Python Agent
- **Backend:** Python FastAPI
- **Communication:** HTTP over TCP/IP
- **Data format:** JSON
- **System monitoring:** psutil
- **Frontend:** React, TypeScript and Lovable
- **Deployment:** Koyeb (planned)

## Collected Metrics

- CPU usage
- RAM usage
- Network upload speed
- Network download speed
- Device hostname
- IP address
- Operating system
- Timestamp

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Server health |
| GET | `/api/devices` | Connected devices |
| GET | `/api/metrics/latest` | Latest telemetry |
| GET | `/api/metrics/history` | Historical telemetry |
| GET | `/api/logs` | Communication logs |
| POST | `/api/telemetry` | Receive telemetry |

## Project Status

- [x] FastAPI backend
- [x] Python client agent
- [x] HTTP communication
- [x] JSON serialization
- [x] Telemetry collection
- [x] Metrics history
- [x] Device registration
- [ ] Public backend deployment
- [ ] Live dashboard integration
- [ ] Wireshark traffic analysis

## Academic Purpose

The project demonstrates client-server communication, HTTP request methods, TCP/IP networking, JSON data exchange, API development and real-time telemetry collection.