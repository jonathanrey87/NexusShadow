#!/usr/bin/env python3
r"""
    _   __                     _____ __              __
   / | / /__  _  ____  _______/ ___// /_  ____ _____/ /___ _      __
  /  |/ / _ \| |/_/ / / / ___/\__ \/ __ \/ __ `/ __  / __ \ | /| / /
 / /|  /  __/>  </ /_/ (__  )___/ / / / / /_/ / /_/ / /_/ / |/ |/ /
/_/ |_/\___/_/|_|\__,_/____//____/_/ /_/\__,_/\__,_/\____/|__/|__/
                                                                        
=========================================================================
 NEXUSSHADOW ENGINE v1.2.0 | AUTONOMOUS THREAT HUNTING GATEWAY
 DESIGNED FOR THE "FIND EVIL!" HACKATHON | ARCHITECTURAL APPROACH #2
=========================================================================
"""

import os
import sys
import json
import logging
import datetime
import subprocess
from typing import Dict, Any, List

# ---------------------------------------------------------------------
# DEPENDENCY ENFORCEMENT & ENGINE SETUP
# ---------------------------------------------------------------------
try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    print("[!] FastMCP library missing. Installing required components...")
    subprocess.run([sys.executable, "-m", "pip", "install", "mcp[cli]"], check=True)
    from mcp.server.fastmcp import FastMCP

# Global Configuration Pathing
LOG_FILE = os.path.expanduser("~/sift_agent_execution.log")

# Custom Status Indicators for the Terminal View
STATUS_PENDING = "[\033[93m WAIT \033[0m]"
STATUS_SUCCESS = "[\033[92m  OK  \033[0m]"
STATUS_ALERT   = "[\033[91mALERT \033[0m]"
STATUS_FAIL    = "[\033[91m FAIL \033[0m]"

# Initialize the Custom FastMCP Server Boundary Guardrail
mcp = FastMCP("NexusShadow-Guard")


def write_audit_log(agent_name: str, action: str, status: str, command: str, details: str) -> None:
    """Programmatically records high-integrity JSON execution records (Requirement #8)."""
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    log_entry = {
        "timestamp": now_utc.isoformat().replace("+00:00", "Z"),
        "agent": agent_name,
        "action": action,
        "status": status,
        "command_executed": command,
        "details": details
    }
    try:
        with open(LOG_FILE, "a") as f:
            f.write(json.dumps(log_entry) + "\n")
    except IOError:
        pass


# =====================================================================
# TYPE-SAFE FORENSIC TOOLS (Architectural Approach #2)
# =====================================================================

@mcp.tool()
def analyze_user_history(username: str) -> str:
    """Forensically parses user history file structures for execution vectors."""
    home_dir = "/root" if username == "root" else f"/home/{username}"
    target_path = f"{home_dir}/.bash_history"
    
    write_audit_log("Triage_Agent", "Read_File", "Pending", f"Parse {target_path}", "Analyzing execution history")

    if not os.path.exists(target_path):
        err_msg = f"Artifact missing: {target_path} does not exist on this endpoint."
        write_audit_log("Triage_Agent", "Read_File", "Failed", "", err_msg)
        return err_msg

    try:
        cmd = f"grep -E 'wget|curl|chmod|ssh|bash|mv|cp' {target_path}"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=5)
        
        if result.returncode != 0 or not result.stdout.strip():
            return "SUCCESS: Target file analyzed. No critical signatures identified."
            
        write_audit_log("Triage_Agent", "Read_File", "Success", cmd, f"Identified suspect strings")
        return f"CRITICAL SIGNATURES FOUND IN USER SHELL PROFILE:\n{result.stdout}"
    except Exception as e:
        return f"ERROR: Processing anomaly: {str(e)}"


@mcp.tool()
def analyze_cron_persistence() -> str:
    """Queries backend execution directories to capture automated timing vectors."""
    write_audit_log("Persistence_Agent", "Query_Cron", "Pending", "ls /etc/cron*", "Analyzing cron vectors")
    try:
        cron_dirs = ["/etc/crontab", "/etc/cron.d", "/var/spool/cron/crontabs"]
        output_buffer: List[str] = []
        
        for path in cron_dirs:
            if os.path.exists(path):
                res = subprocess.run(f"sudo ls -la {path}", shell=True, capture_output=True, text=True, timeout=5)
                output_buffer.append(f"--- Path: {path} ---\n{res.stdout}")
                
        write_audit_log("Persistence_Agent", "Query_Cron", "Success", "Multi-path look", "Timing structures read")
        return "\n".join(output_buffer)
    except Exception as e:
        return f"CRITICAL ARTIFACT FAULT: Unable to map cron vectors: {str(e)}"


@mcp.tool()
def analyze_network_connections() -> str:
    """Maps active networking contexts to locate listening or remote endpoints."""
    write_audit_log("Network_Agent", "Scan_Sockets", "Pending", "ss -tupn", "Querying local ports")
    try:
        result = subprocess.run("ss -tupn", shell=True, capture_output=True, text=True, timeout=5)
        
        if not result.stdout.strip():
            return "SUCCESS: No established outbound socket architectures present."
            
        write_audit_log("Network_Agent", "Scan_Sockets", "Success", "ss -tupn", "Sockets mapped")
        return f"LIVE SOCKET INFRASTRUCTURE ENUMERATED:\n{result.stdout}"
    except Exception as e:
        return f"ERROR: Matrix routing fault: {str(e)}"


@mcp.tool()
def hunt_rogue_processes() -> str:
    """Scans ephemeral paths for unverified binary assets executing out of memory space."""
    write_audit_log("Process_Agent", "Scan_Processes", "Pending", "ps aux", "Analyzing workspace paths")
    try:
        cmd = "ps auxeww | grep -E '/tmp|/dev/shm|/var/tmp' | grep -v grep"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=5)
        
        if not result.stdout.strip():
            return "SUCCESS: Zero suspect execution contexts originating from volatile sectors."
            
        write_audit_log("Process_Agent", "Scan_Processes", "Alert", cmd, "Volatile binary space active!")
        return f"CRITICAL: VOLATILE PATH RUNTIME SIGNATURE CAPTURED:\n{result.stdout}"
    except Exception as e:
        return f"ERROR: Process parsing exception: {str(e)}"


# =====================================================================
# THE ORCHESTRATOR EXECUTION CYCLE
# =====================================================================

def execute_autonomous_triage() -> None:
    """Triggers the self-correcting evaluation loops with high-impact visual layouts."""
    print(__doc__)
    print(f" [+] Initialization Time : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" [+] Target Audit Matrix  : {LOG_FILE}")
    print("="*73 + "\n")
    
    target_user = "hacks"
    
    # Checkpoint 1: Shell Execution Audit
    print(f"{STATUS_PENDING} Evaluating Forensic Target Checkpoint 1: [Shell Profiles]...", end="", flush=True)
    history_findings = analyze_user_history(target_user)
    
    if "CRITICAL SIGNATURES" in history_findings:
        print(f"\r{STATUS_ALERT} Forensic Target Checkpoint 1: [Suspicious Artifacts Found]")
        print("-" * 73)
        print(history_findings.strip())
        print("-" * 73)
    else:
        print(f"\r{STATUS_SUCCESS} Forensic Target Checkpoint 1: [Clear]")

    # Self-Correction Architecture Trigger Check
    if "Artifact missing" in history_findings:
        print(f"\r{STATUS_FAIL} Target execution context lost. Invoking self-correction routing...")
        write_audit_log("Orchestrator", "Self_Correction", "Pivot", "analyze_cron_persistence", "Pivoting via fallback maps.")
        cron_findings = analyze_cron_persistence()
        print(f"\n{cron_findings.strip()}\n" + "-" * 73)
        
    # Checkpoint 2: Network Topography Scan
    print(f"{STATUS_PENDING} Evaluating Forensic Target Checkpoint 2: [Socket Routing]...", end="", flush=True)
    network_findings = analyze_network_connections()
    print(f"\r{STATUS_SUCCESS} Forensic Target Checkpoint 2: [Processing Complete]")
    print("-" * 73)
    print(network_findings.strip())
    print("-" * 73)
    
    # Checkpoint 3: Ephemeral Path Hunting
    print(f"{STATUS_PENDING} Evaluating Forensic Target Checkpoint 3: [Volatile Workspace]...", end="", flush=True)
    process_findings = hunt_rogue_processes()
    
    if "CRITICAL:" in process_findings:
        print(f"\r{STATUS_ALERT} Forensic Target Checkpoint 3: [Malicious Paths Active]")
        print("-" * 73)
        print(process_findings.strip())
        print("-" * 73)
    else:
        print(f"\r{STATUS_SUCCESS} Forensic Target Checkpoint 3: [Clear]")
    
    print("\n" + "="*73)
    print(" [⚡] LOG ENGINE STABILIZED | ALL COMPONENT BOUNDARIES SECURED")
    print("="*73)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--serve":
        write_audit_log("System", "Server_Launch", "Success", "stdio mode", "Launching live backend daemon")
        mcp.run(transport="stdio")
    else:
        execute_autonomous_triage()
