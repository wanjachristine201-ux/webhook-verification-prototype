# Learning & Blocker Journal

## Assignment 1 — Meridian Pivot

### Learner

Christine Wanja

### Unfamiliar Technology

Webhook Verification

---

## Entry 1 — Project Setup

### Goal

Set up a Python environment for the webhook verification mini-prototype.

### What I Did

* Confirmed that Python was installed.
* Created the `webhook-verification-prototype` project folder.
* Opened the project in VS Code.
* Created a Python virtual environment using `.venv`.
* Activated the virtual environment.

### What I Learned

I learned that a virtual environment provides an isolated Python environment for a project. This helps keep the project's packages separate from packages used by other Python projects.

### Blocker

No blocker encountered.

### Result

The virtual environment was successfully created and activated.

---

## Entry 2 — Installing the Web Framework

### Goal

Install the tools needed to create and run the webhook prototype.

### What I Did

Installed:

* FastAPI
* Uvicorn

### What I Learned

I learned that FastAPI helps me create the web application and its endpoints, while Uvicorn runs the application and listens for incoming web requests.

### Blocker

No blocker encountered.

### Result

FastAPI and Uvicorn were successfully installed.

A pip upgrade notification appeared, but it was not an error and did not prevent the project from continuing.

---

## Entry 3 — First Working Application

### Goal

Create and run a basic FastAPI application.

### What I Did

Created `main.py` and added a basic FastAPI application with a home endpoint.

Started the application using Uvicorn.

### What I Learned

I learned how a FastAPI application is created and how Uvicorn runs it locally.

I also learned that `main:app` tells Uvicorn to find the `app` object inside `main.py`.

### Test Result

The local application successfully opened at:

`http://127.0.0.1:8000`

The application returned:

`Webhook verification prototype is running`

### Blocker

No blocker encountered.

### Result

Basic FastAPI application successfully running.

---

## Entry 4 — Creating the Webhook Endpoint

### Goal

Create a dedicated endpoint that can receive webhook requests.

### What I Did

Added a POST `/webhook` endpoint to the FastAPI application.

### What I Learned

I learned that a webhook endpoint is a specific location where another system can send event information to our application.

I also learned that POST is appropriate for sending information to the endpoint.

### Blocker

No blocker encountered.

### Observation

When the Python file changed, Uvicorn automatically detected the change and reloaded the application because the server was started with `--reload`.

A browser request for `favicon.ico` returned a 404 because no favicon file had been created. This did not affect the prototype.

### Result

The `/webhook` endpoint was created successfully and the application restarted successfully.

---

## Next Goal

Test the `/webhook` endpoint by sending it an actual POST request, then continue toward webhook signature verification.

---

## Time Tracking

| Activity              | Planned Time   | Actual Time    |
| --------------------- | -------------- | -------------- |
| Project setup         | To be recorded | To be recorded |
| FastAPI/Uvicorn setup | To be recorded | To be recorded |
| First application     | To be recorded | To be recorded |
| Webhook endpoint      | To be recorded | To be recorded |

---

## Final Reflection

To be completed after the prototype is finished.

I will record:

* What I learned
* What was difficult
* The biggest blocker
* How I solved problems
* What I would do differently
* Whether I completed the prototype within my time-box
