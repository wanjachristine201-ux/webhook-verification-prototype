# Webhook Verification Prototype

## Assignment 1 — Meridian Pivot

### Project Objective
Building a small prototype to learn and demonstrate webhook signature verification using Python and FastAPI.

### Why This Prototype?
Webhook verification was assigned as my individual technology stack for the solo reconnaissance phase. The goal is to build a secure web service that receives webhook payloads and verifies their authenticity using cryptographic signatures.

### Technology Stack
* Python
* FastAPI
* Uvicorn
* python-dotenv
* `hmac` & `hashlib` (Standard Library)
* VS Code
* Git & GitHub

### Completed Progress
* [x] Python environment confirmed
* [x] Project folder created
* [x] Python virtual environment (`.venv`) created and activated
* [x] FastAPI, Uvicorn, and `python-dotenv` installed
* [x] FastAPI application created
* [x] Local application started successfully with Uvicorn
* [x] Home `GET /` endpoint tested successfully
* [x] `/webhook` `POST` endpoint created with Pydantic payload validation
* [x] Tested receiving a webhook payload via Swagger UI and `curl`
* [x] Implemented HMAC-SHA256 webhook signature verification (`X-Signature` header)
* [x] Tested missing signature header (HTTP 401 Unauthorized)
* [x] Tested invalid webhook signature (HTTP 401 Unauthorized)
* [x] Tested valid webhook signature (HTTP 200 OK)
* [x] Completed Learning and Blocker Journal
* [x] Final prototype review & pushed to GitHub

### Prototype Capabilities
The finished mini-prototype successfully demonstrates:
1. Receiving JSON webhook requests.
2. Validating event data using Pydantic (`event`, `order_id`).
3. Loading secrets securely via `.env` files using `python-dotenv`.
4. Verifying request authenticity with `HMAC-SHA256` and constant-time comparison (`hmac.compare_digest`).
5. Accepting valid requests (HTTP 200 OK) and rejecting unauthorized requests (HTTP 401 Unauthorized).

### Status
**Completed — Assignment 1**