# PYSOCKET API SERVER

A lightweight, zero-dependency custom API server built entirely on raw Python `socket` libraries. This project implements a custom bidirectional communication protocol to stream text and image data between a backend logic core and a web/frontend interface, eliminating the overhead of standard web frameworks like Flask or Django.

## Overview

This server serves as a high-performance "middleman" for Inter-Process Communication (IPC). It functions by holding the latest state in memory and serving it via a custom HTTP loop. It was designed to demonstrate low-level networking concepts, specifically manual TCP handshake handling, buffer management for large payloads (Base64 images), and custom protocol design.

### Core Capabilities
* **Zero Frameworks:** Built on Python's standard `socket` and `json` libraries.
* **Universal Bridge:** Connects Python backend logic to any frontend (Web, Swift, React) via standard HTTP.
* **Image Streaming:** Custom buffer logic to handle Base64 image transmission without truncation.
* **Live Dashboard:** Includes a lightweight HTML/JS frontend for real-time data visualization.

## Architecture

The system consists of two main components:
1.  **Pipeline Server (`pipeline_server.py`):** Opens a TCP socket on port 8080. It parses incoming raw bytes, identifies HTTP headers, and routes JSON payloads to an in-memory state store.
2.  **Sender Client (`sender.py`):** A wrapper class that formats Python objects (strings, files) into the specific JSON protocol expected by the server.

## Installation

### Prerequisites
* Python 3.8+
* `Pillow` (Required for image processing/validation only)

```bash
pip install Pillow