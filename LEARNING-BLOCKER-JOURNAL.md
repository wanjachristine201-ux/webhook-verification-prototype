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

http://127.0.0.1:8000/docs

and selected the POST `/webhook` endpoint.

After clicking "Try it out", Swagger initially showed:

"No parameters"

There was no request body field where I could enter JSON data.

### Blocker

I did not understand why Swagger was not giving me a place to enter the webhook data.

### What I Learned

I learned that FastAPI needs to know the expected structure of the incoming request body before Swagger can automatically display a request body.

### How I Solved It

I added Pydantic to the application and created a model for the webhook payload.

The model contains:

class WebhookPayload(BaseModel):
    event: str
    order_id: str

I then changed the webhook endpoint to accept the WebhookPayload model.

After saving the changes and refreshing Swagger, the Request Body section appeared.

### Result

Swagger successfully displayed a JSON request body for the webhook.

I was then able to enter a test webhook payload and send it using the Swagger interface.

## Entry 7 — JSONDecodeError Blocker

### Goal

Send a test request to the webhook endpoint.

### What Happened

During an earlier webhook test, the application returned a 500 Internal Server Error.

The terminal showed a JSONDecodeError.

### What Caused the Problem

The application was trying to read JSON from the incoming request, but the request did not contain valid JSON data.

### What I Learned

I learned that the webhook needs a valid JSON request body when the application expects JSON data.

I also learned that an error message can help me understand what the application was trying to do when something went wrong.

### How I Solved It

I changed the endpoint to use the Pydantic WebhookPayload model so that FastAPI could understand and validate the expected request structure.

### Lesson

I learned that an error does not necessarily mean that the whole application is broken. Reading the error message can help identify the specific problem.

---

## Entry 8 — Successfully Receiving a Webhook Payload

### Goal

Confirm that the webhook can receive a real JSON payload.

### What I Did

I used Swagger UI to send a POST request to:

http://127.0.0.1:8000/webhook

I used this test payload:

{
  "event": "order.created",
  "order_id": "12345"
}

### Result

The server returned 200 OK.

The response contained the message:

Webhook received successfully

The response also returned the event and order ID that were sent in the request.

### What I Learned

I learned how a webhook request travels into a FastAPI endpoint.

I also learned that a 200 OK response indicates that the application successfully received and processed the test request.

### Additional Learning

I learned that Swagger UI can be used to test an API endpoint without building a separate frontend or connecting another external application.

### Result

The webhook receiver is working successfully.

---

## Entry 9 — Understanding Pydantic Validation

### Goal

Understand why the WebhookPayload model was added.

### What I Learned

I learned that Pydantic allows us to describe what information our webhook expects.

The model contains an event and an order_id.

The webhook therefore expects:

* an event
* an order_id

Both values are expected to be strings.

### Why This Was Useful

Before adding the model, Swagger did not know what the webhook request body should look like.

After adding the model, FastAPI was able to:

* understand the expected request structure
* show the request body in Swagger
* validate incoming data

### Result

I now understand that the Pydantic model acts like a structure or checklist for the information expected by the webhook.

---

## Entry 10 — Current Webhook Prototype Status

### What Has Been Completed

The following parts of the prototype are currently working:

* Python environment
* FastAPI
* Uvicorn
* Basic FastAPI application
* GET / endpoint
* POST /webhook endpoint
* JSON request body
* Pydantic request model
* Swagger testing
* Successful webhook request
* Git repository
* GitHub repository
* GitHub push

### Current Test

The webhook successfully accepts an order.created event with an order ID of 12345 and returns 200 OK.

### What Has Not Been Completed

The webhook currently accepts and processes the request, but it does not yet verify whether the sender is trusted.

### Next Goal

Add webhook signature verification.

---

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

Creates a signature using a shared secret.

↓

Webhook Request

↓

Our FastAPI Application

↓

Verifies the signature.

↓

If the signature is correct: Accept the request.

If the signature is incorrect: Reject the request.

### Current Status

Webhook receiving: Complete

Webhook verification: Not yet implemented

---

## Entry 12 — Environment Variables and HMAC Signature Verification

### Goal
Implement HMAC-SHA256 signature verification for the `/webhook` endpoint to ensure requests come from a trusted sender and have not been tampered with.

### What I Did
* Installed `python-dotenv` to load local environment variables.
* Created a `.env` file in the project root containing `WEBHOOK_SECRET`.
* Confirmed that `.env` is listed inside `.gitignore` so secrets are never pushed to GitHub.
* Updated `main.py` using `hmac` and `hashlib` to calculate expected signatures and compare them against incoming `X-Signature` request headers using `hmac.compare_digest`.

### Blocker Encountered
I was initially unsure where to place the `.env` file because the `.venv` folder contains many subfolders (`include`, `Lib`, `Scripts`).

### What I Learned
* `.env` must be placed in the project **root directory**, not inside `.venv/`. The `.venv` directory is strictly reserved for installed Python packages.
* Using `os.getenv()` with `python-dotenv` keeps sensitive secrets out of source code.
* Using `hmac.compare_digest()` prevents timing attacks during string comparison.

### Result
The `/webhook` endpoint now requires a valid `X-Signature` header to accept requests, returning HTTP 401 Unauthorized if the header is missing or incorrect.

---

## Entry 13 — PowerShell JSON Formatting & HMAC Payload Verification Blockers

### Goal
Perform live `curl` verification tests for missing headers, invalid signatures, and valid HMAC-SHA256 signatures.

### Blockers Encountered
1. **PowerShell `curl` JSON Parsing Error:** When sending raw JSON using single quotes (`'{"event": ...}'`), PowerShell stripped the internal double quotes, causing FastAPI to throw a `JSONDecodeError` (`Expecting property name enclosed in double quotes`).
2. **Signature Mismatch on Manual Hash:** Calculating the hash from a manual raw string caused a signature mismatch because Pydantic's `.model_dump_json()` formats JSON whitespace and key serialization strictly.

### How I Solved Them
1. **PowerShell Escaping:** Fixed the `curl.exe` payload format by escaping double quotes inside the JSON string using backticks (`"{\`"event\`": ...}"`).
2. **Exact Model Hashing:** Ran a Python command importing `WebhookPayload` directly to calculate the exact HMAC-SHA256 signature generated by the model for the test payload (`3efe3efa4900ceb5698aaab595ef1f5c166310599f7b6991b22785b9b51f527d`).

### Result
All three test cases passed successfully:
* **Missing Header:** HTTP 401 (`Missing X-Signature header`)
* **Invalid Signature:** HTTP 401 (`Invalid webhook signature`)
* **Valid Signature:** HTTP 200 OK (`Webhook received and verified successfully`)

# Current Prototype Progress

| Component | Status |
|---|---|
| Python environment | Complete |
| FastAPI installation | Complete |
| Uvicorn setup | Complete |
| Basic application | Complete |
| GET / endpoint | Complete |
| POST /webhook endpoint | Complete |
| JSON request body | Complete |
| Pydantic validation | Complete |
| Swagger testing | Complete |
| Git repository | Complete |
| GitHub repository | Complete |
| Webhook successfully received | Complete |
| Webhook signature verification | Complete |
| Valid signature test | Complete |
| Invalid signature test | Complete |

# Time Tracking

| Activity | Planned Time | Actual Time |
|---|---|---|
| Project setup | 30 mins | 25 mins |
| FastAPI/Uvicorn setup | 30 mins | 20 mins |
| First application | 30 mins | 20 mins |
| Webhook endpoint | 45 mins | 30 mins |
| Request body and validation | 45 mins | 40 mins |
| Debugging (Swagger & JSON errors) | 45 mins | 50 mins |
| Git/GitHub setup & Auth fix | 30 mins | 45 mins |
| Webhook verification & testing | 60 mins | 60 mins |

# Final Reflection

* **What I learned:** How HMAC-SHA256 signature verification protects webhooks, how to handle secrets using `.env` files safely, and how Pydantic models validate request bodies in FastAPI.
* **What was difficult:** Resolving PowerShell quote-escaping issues during `curl` testing and matching raw JSON string hashes with Pydantic serialization.
* **The biggest blocker:** Understanding why PowerShell stripped quotes from raw JSON strings, resulting in `JSONDecodeError`.
* **How I solved problems:** Escaped double quotes using backticks in PowerShell and used Python commands to generate exact hashes directly from `WebhookPayload`.
* **What I would do differently:** Use a separate API client like Postman or Insomnia earlier to avoid shell-specific JSON escaping issues during testing.
* **Time-box completion:** Yes, completed the mini-prototype fully within the assigned time-box[cite: 1].
* **What I learned about webhook verification:** Webhook verification relies on a shared secret between sender and receiver to compute matching cryptographic signatures, keeping the endpoint secure against spoofed requests.
* **What I would improve if I had more time:** Add automatic secret rotation and support timestamp headers (`X-Timestamp`) to prevent replay attacks.