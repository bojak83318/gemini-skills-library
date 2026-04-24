# Kasm API Reference

The Kasm API enables programmatic control of users, sessions, and system configuration.

## Authentication
Authentication requires an **API Key** and **API Secret** generated via `Settings -> Developers`.
- **Method**: Send as JSON data in the request body.
- **Base URL**: `https://<kasm_host>/api/public/`

## Key Public Endpoints

### Sessions (Kasms)
- `POST /request_kasm`: Provision a workspace session. Requires `image_id`.
- `POST /get_kasm_status`: Check status of a provisioning request.
- `POST /destroy_kasm`: Terminate an active session. Requires `kasm_id`.
- `GET /get_kasms`: List active sessions for the authenticated user.

### Images & Infrastructure
- `GET /get_images`: List available workspace images and their IDs.
- `GET /get_zones`: List deployment zones.

### User Management
- `POST /create_user`: Create a new Kasm user.
- `POST /add_user_group`: Add a user to a group for permissions.

## Error Handling
Errors return a standard JSON object with an `error_message` field.
Example: `{"error_message": "Invalid API Key"}`
