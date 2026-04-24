# Kasm Custom Image Development

Guidelines for building and configuring custom workspace images.

## Core Components
- **Base Image**: Usually starts from `kasmweb/core-ubuntu-focal` or similar.
- **User**: Default user is `kasm-user` (UID 1000).
- **Startup**: Applications are typically managed by a `VNC` or `Window Manager` entry point.

## Customization Workflow
1. **Dockerfile**: Install dependencies, copy assets, and set permissions.
2. **Layer Cleaning**: Always clean apt caches to keep images slim.
3. **Sudo Access**: If required, add `kasm-user` to sudoers or use environment variables like `ENABLE_SUDO=1` (if supported by base).

## Workspace Schema (Basic)
When defining a workspace in the UI or via API:
- `image_src`: The Docker image tag (e.g., `my-repo/my-image:latest`).
- `container_config`: JSON blob for Docker runtime (e.g., `{"shm_size": "512m"}`).
- `cores` / `memory`: Resource limits.
- `enabled`: Boolean to make it visible to users.

## Best Practices
- Use **privileged mode** only when necessary (e.g., for Tailscale/TUN).
- Persist data via **Volume Mappings** rather than internal image state.
