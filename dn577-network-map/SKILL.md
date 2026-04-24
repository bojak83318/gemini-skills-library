---
name: dn577-network-map
description: Provides the current Tailscale network map for the dn577 project. Use this skill to retrieve IPs for the host, dockge-lxc, kasm-vm, ffmpeg-service, and vsrail-novnc.
---

# DN577 Network Map

This skill maintains the authoritative Tailscale IP addresses for all components in the dn577 ecosystem.

## Network Map

*   **Host (dn577):** `100.65.27.72`
*   **dockge-lxc (React App):** `100.96.229.104` (Ports 5001, 3000)
*   **kasm-vm (Docker 2c6a246bca07):** `100.66.77.75` (Port 20128)
*   **ffmpeg-service (Vision Backend):** `100.113.95.2` (Port 8080)
*   **vsrail-novnc (macOS Proxy):** `100.81.65.41` (Port 6080)

## Usage

Use these IPs to establish SSH tunnels or direct cross-container communication via the Tailscale network.
