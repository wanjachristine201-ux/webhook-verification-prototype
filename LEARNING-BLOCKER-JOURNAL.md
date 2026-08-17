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

## Entry 5 — GitHub Setup and Authentication Blocker

### Goal

Connect the local webhook verification prototype to GitHub so that the code and learning documentation are stored online.

### What I Did

- Confirmed that Git was installed.
- Initialized a Git repository in the project folder.
- Created a `.gitignore` file to exclude `.venv`, `__pycache__`, and `.pyc` files.
- Staged the project files.
- Created the first Git commit.
- Initially attempted to publish to the `christineW-dev` repository.
- GitHub rejected the push with a 403 permission error because the authenticated GitHub account was `wanjachristine201-ux`.
- Decided that the project should belong to `wanjachristine201-ux`.
- Created the `webhook-verification-prototype` repository under `wanjachristine201-ux`.
- Changed the Git remote to the correct repository.
- Successfully pushed the `master` branch to GitHub.

### Blocker Encountered

GitHub initially rejected the push:

`Permission to christineW-dev/webhook-verification-prototype.git denied to wanjachristine201-ux.`

### What I Learned

I learned that the GitHub account authenticated for pushing must have permission to the target repository.

I also learned that a local Git repository can have a remote destination configured using `origin`, and that the remote can be changed when the project needs to point to a different GitHub repository.

### How I Solved It

I checked the Git remote, identified that it pointed to the wrong GitHub account, created the correct repository under `wanjachristine201-ux`, changed the remote URL, and successfully pushed the project.

### Result

The project was successfully published to GitHub.

### Evidence

Successful push:

`master -> master`

Commit:

`371c9b9 — Initial webhook verification prototype setup`

## Entry 6 — Webhook Request Body Blocker

### Goal

Test the `/webhook` endpoint using FastAPI's interactive Swagger documentation.

### What Happened

I opened:

`http://127.0.0.1:8000/docs`

and selected the POST `/webhook` endpoint.

After clicking `Try it out`, Swagger showed:

`No parameters`

There was no request body field where I could enter JSON data.

### Blocker

I did not understand why Swagger was not giving me a place to enter the webhook data.

### What I Learned

I learned that FastAPI needs to know the expected structure of the incoming request body before Swagger can automatically display a request-body form.
### How I Solved It

I added Pydantic to the application and created a model for the webhook payload:

```python
class WebhookPayload(BaseModel):
    event: str
    order_id: str
I then changed the webhook endpoint so that it accepts:

payload: WebhookPayload

After saving the changes and refreshing Swagger, the Request Body section appeared.

Result

Swagger successfully displayed a JSON request body for the webhook.

## Entry 7 — JSONDecodeError Blocker
Goal

Send a test request to the webhook endpoint.

### What Happened

During an earlier webhook test, the application returned:

500 Internal Server Error

The terminal showed a:

JSONDecodeError

### What Caused the Problem

The application was trying to read JSON from the incoming request, but the request did not contain valid JSON data.

### What I Learned

I learned that the webhook needs a valid JSON request body when the application expects JSON data.

I also learned that an error message can help me understand what the application was trying to do when something went wrong.

### How I Solved It

I changed the endpoint to use the Pydantic WebhookPayload model so that FastAPI could understand and validate the expected request structure.

### Lesson

I learned that an error does not necessarily mean that the whole application is broken. Reading the error message can help identify the specific problem.

## Entry 8 — Successfully Receiving a Webhook Payload
### Goal

Confirm that the webhook can receive a real JSON payload.

### What I Did

I used Swagger UI to send a POST request to:

http://127.0.0.1:8000/webhook

I used the following test payload:

{
  "event": "order.created",
  "order_id": "12345"
}
Result

The server returned:

200 OK

The response body was:

{
  "message": "Webhook received successfully",
  "payload": {
    "event": "order.created",
    "order_id": "12345"
  }
}
### What I Learned

I learned how a webhook request travels into a FastAPI endpoint.

I also learned that a 200 OK response indicates that the application successfully received and processed the test request.

Additional Learning

I learned that Swagger UI can be used to test an API endpoint without building a separate frontend or connecting another external application.

Result

The webhook receiver is working successfully.

## Entry 9 — Understanding Pydantic Validation
### Goal

Understand why the WebhookPayload model was added.

### What I Learned

I learned that Pydantic allows us to describe what information our webhook expects.

The model contains:

class WebhookPayload(BaseModel):
    event: str
    order_id: str

This means that the webhook expects:

an event
an order_id

Both values are expected to be strings.

### Why This Was Useful

Before adding the model, Swagger did not know what the webhook request body should look like.

After adding the model, FastAPI was able to:

understand the expected request structure
show the request body in Swagger
validate incoming data
Result

I now understand that the Pydantic model acts like a structure or checklist for the information expected by the webhook.

## Entry 10 — Current Webhook Prototype Status
### What Has Been Completed

The following parts of the prototype are currently working:

Python environment
FastAPI
Uvicorn
Basic FastAPI application
GET / endpoint
POST /webhook endpoint
JSON request body
Pydantic request model
Swagger testing
Successful webhook request
Git repository
GitHub repository
GitHub push
Current Test

The webhook successfully accepts:

{
  "event": "order.created",
  "order_id": "12345"
}

and returns:

200 OK

What Has Not Been Completed

The webhook currently accepts and processes the request, but it does not yet verify whether the sender is trusted.

### Next Goal

Add webhook signature verification.

## Entry 11 — Learning About Webhook Verification
### Goal

Understand how the application can determine whether an incoming webhook is from a trusted sender.

### What I Understand So Far

Receiving a webhook is only one part of the problem.

A webhook endpoint also needs a way to determine whether the incoming request is genuine.

I understand this using the idea of a secret handshake.

The trusted sender and receiver can share a secret. The sender uses the secret to create a signature for the webhook request.

The receiving application can then calculate and check the signature.

The basic idea is:

Trusted Sender
      |
      | Creates signature
      | using shared secret
      v
Webhook Request
      |
      v
Our FastAPI Application
      |
      | Verifies signature
      |
      +------ Correct ------> Accept
      |
      +------ Incorrect ----> Reject
Current Status

Webhook receiving: Complete

Webhook verification: Not yet implemented

### Next Step

Implement a simple webhook signature verification mechanism.

Then test:

A webhook with a valid signature.
A webhook with an invalid signature.

### Current Prototype Progress
| Component                      | Status          |
| ------------------------------ | --------------- |
| Python environment             | Complete        |
| FastAPI installation           | Complete        |
| Uvicorn setup                  | Complete        |
| Basic application              | Complete        |
| GET `/` endpoint               | Complete        |
| POST `/webhook` endpoint       | Complete        |
| JSON request body              | Complete        |
| Pydantic validation            | Complete        |
| Swagger testing                | Complete        |
| Git repository                 | Complete        |
| GitHub repository              | Complete        |
| Webhook successfully received  | Complete        |
| Webhook signature verification | Not yet started |
| Valid signature test           | Not yet started |
| Invalid signature test         | Not yet started |


### Time Tracking
| Activity                    | Planned Time   | Actual Time    |
| --------------------------- | -------------- | -------------- |
| Project setup               | To be recorded | To be recorded |
| FastAPI/Uvicorn setup       | To be recorded | To be recorded |
| First application           | To be recorded | To be recorded |
| Webhook endpoint            | To be recorded | To be recorded |
| Request body and validation | To be recorded | To be recorded |
| Debugging                   | To be recorded | To be recorded |
| Git/GitHub setup            | To be recorded | To be recorded |
| Webhook verification        | To be recorded | To be recorded |


Final Reflection

To be completed after the prototype is finished.

I will record:

What I learned
What was difficult
The biggest blocker
How I solved problems
What I would do differently
Whether I completed the prototype within my time-box
What I learned about webhook verification
What I would improve if I had more time
