# 🎭 NexusShadow 

> An Autonomous Incident Response Framework & Type-Safe Forensic Toolchain built for the SANS SIFT Workstation.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Protocol: MCP](https://img.shields.io/badge/Protocol-MCP-orange.svg)](https://modelcontextprotocol.io)

**NexusShadow** is an automated digital forensics and incident response (DFIR) triage tool designed to safely bridge autonomous AI reasoning loops with low-level system forensic binaries. Built specifically for the *Find Evil!* challenge, it solves a critical defensive security problem: **accelerating breach triage velocity without risking evidence spoliation or command hallucinations.**

---

## 🛠️ Architectural Blueprint (MCP Approach #2)

Unlike naive AI security scripts that give an LLM raw, unconstrained access to a root shell bash environment, NexusShadow enforces strict security boundaries using the **Model Context Protocol (MCP)** via standard I/O duplex communication streams. 

The AI Orchestrator Client cannot generate arbitrary commands. It is explicitly limited to invoking strict, type-safe Python forensic tools exposed by the background engine.
┌────────────────────────────────────────┐
              │          AI Orchestrator Client        │
              │             (Agent_brain.py)           │
              └───────────────────┬────────────────────┘
                                  │
                   JSON-RPC Schema Handshake
                   & Tool Invocations over Stdio
                                  │
                                  ▼
              ┌────────────────────────────────────────┐
              │          MCP Forensic Server           │
              │            (Triage_agent.py)           │
              └───────────────────┬────────────────────┘
                                  │
            Strict, Read-Only Forensic Tool Execution
                                  │
     ┌───────────────────┬────────┴──────────┬──────────────────┐
     ▼                   ▼                   ▼                  ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│  User History   │ │ Cron Persistence│ │ Network Sockets │ │ Rogue Process   │
│   Analytics     │ │   Enumeration   │ │   Infrastr.     │ │ Memory Tracking │
└─────────────────┘ └─────────────────┘ └─────────────────┘ └─────────────────┘


---

## ✨ Features & Core Capabilities

* **Type-Safe Forensic Hooks:** Implements dedicated tool boundaries for user shell history auditing, system crontab validation, active TCP/UDP network socket mapping, and memory path execution tracking.
* **Autonomous Self-Correction Loop:** Built-in resilience engine. If a targeted forensic artifact is corrupted, missing, or altered by an adversary, the agent catches the exception state, updates its strategy matrix, and dynamically shifts to an alternative triage tool rather than halting.
* **High-Integrity Telemetry (Requirement #8 compliance):** Automatically serializes every analytical pivot, tool interaction, and execution argument into a structured, machine-readable JSON log file (`~/sift_agent_execution.log`) embedded with precise UTC microsecond timestamps for forensic audit verification.
* **DFIR Professional UX:** Color-coded standard error stream feedback (`[ INFO ]`, `[ EXEC ]`, `[ SYSTEM ]`) designed for clear tracking in high-stress operational environments.

---

## 🚀 Quick Start & Live Demonstration

### 1. Prerequisites
Ensure you are running on a **SANS SIFT Workstation** environment with Python 3.10+ and an active virtual environment configuration.

### 2. Execution Setup
Clone the repository and verify the scripts sit within your local deployment workspace:
```bash
git clone [https://github.com/jonathanrey87/NexusShadow.git](https://github.com/jonathanrey87/NexusShadow.git)
cd NexusShadow
Initialize the automated forensic investigation matrix by invoking the orchestrator client:

Bash
python3 ./Agent_brain.py
3. Monitoring Live Audit Trails
In a parallel terminal window, monitor the machine-readable telemetry stream executing in real time:

Bash
tail -f ~/sift_agent_execution.log
📂 Repository Structure
Plaintext
NexusShadow/
├── .gitignore          # Safeguards local runtime logs from public repository staging
├── Agent_brain.py      # Front-end Orchestrator Client / AI Decision Engine
└── Triage_agent.py     # Back-end Type-Safe Model Context Protocol Server
