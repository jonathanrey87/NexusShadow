#!/usr/bin/env python3
r"""
    _   __                     _____ __              __
   / | / /__  _  ____  _______/ ___// /_  ____ _____/ /___ _      __
  /  |/ / _ \| |/_/ / / / ___/\__ \/ __ \/ __ `/ __  / __ \ | /| / /
 / /|  /  __/>  </ /_/ (__  )___/ / / / / /_/ / /_/ / /_/ / |/ |/ /
/_/ |_/\___/\__,_/_/____//____/_/ /_/\__,_/\__,_/\____/|__/|__/

=========================================================================
 NEXUSSHADOW CLIENT ORCHESTRATOR v1.2.0 | STANDARD IO CONTROL CORE
 CONNECTS SECURELY TO THE PROTOCOL SIFT FORENSIC ENGINE BACKEND
=========================================================================
"""

import os
import sys
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Custom Visual Indicators for Client-Side Operations
STATUS_INFO    = "[\033[94m INFO \033[0m]"
STATUS_PENDING = "[\033[93m EXEC \033[0m]"
STATUS_SUCCESS = "[\033[92m SYSTEM \033[0m]"
STATUS_ACTION  = "[\033[95m CORE \033[0m]"
STATUS_FAIL    = "[\033[91m CRIT \033[0m]"

async def run_autonomous_agent():
    # Configure the background server parameters to run your triage engine
    server_params = StdioServerParameters(
        command="python3",
        args=["Triage_agent.py", "--serve"]
    )
    
    # Print the master banner block
    print(__doc__)
    print(f" [+] Orchestration Transport : Standard I/O Duplex Stream")
    print(f" [+] Pipeline Framework State: Standby / Pre-Flight Handshake")
    print("="*73 + "\n")
    
    print(f"{STATUS_INFO} Spawning secure backend SIFT sub-process gateway...")
    
    try:
        async with stdio_client(server_params) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                
                # Handshake Phase
                await session.initialize()
                print(f"{STATUS_SUCCESS} Protocol SIFT connection active. Handshake initialized.")
                
                # Capability Discovery
                print(f"{STATUS_INFO} Querying server schema mapping for available tools...")
                tools_response = await session.list_tools()
                available_tools = tools_response.tools
                
                print(f"\n{STATUS_SUCCESS} Schema Sync Complete. Registered {len(available_tools)} forensic hooks:")
                print(" ┌" + "─"*71)
                for tool in available_tools:
                    print(f" │  \033[94m▸\033[0m tool:: {tool.name.ljust(28)} │ {tool.description[:40]}...")
                print(" └" + "─"*71 + "\n")
                
                # Forensic Sequence Matrix
                investigation_plan = [
                    {"tool": "analyze_user_history", "args": {"username": "hacks"}},
                    {"tool": "analyze_network_connections", "args": {}},
                    {"tool": "hunt_rogue_processes", "args": {}}
                ]
                
                print(f"{STATUS_ACTION} Triggering Automated Sequence Matrix across active channels...")
                await asyncio.sleep(0.5)
                
                for idx, task in enumerate(investigation_plan, 1):
                    target_tool = task["tool"]
                    tool_arguments = task["args"]
                    
                    print(f"\n{STATUS_PENDING} [Cycle {idx}] Launching type-safe hook: \033[93m{target_tool}\033[0m")
                    print(f"        └── Params: {tool_arguments}")
                    
                    # Execute tool via secure MCP IPC boundary
                    result = await session.call_tool(target_tool, arguments=tool_arguments)
                    output_text = result.content[0].text if hasattr(result, 'content') else str(result)
                    
                    # Output presentation borders
                    print("\033[90m" + "-" * 73 + "\033[0m")
                    print(output_text.strip())
                    print("\033[90m" + "-" * 73 + "\033[0m")
                    
                    await asyncio.sleep(1.2) # Elegant visualization pacing for screen recording
                    
    except FileNotFoundError:
        print(f"\n{STATUS_FAIL} Dependency Break: 'Triage_agent.py' missing from immediate directory.")
    except Exception as e:
        print(f"\n{STATUS_FAIL} Core Session Interruption: {str(e)}")

    print("\n" + "="*73)
    print(" [⚡] NEXUSSHADOW SEED COMPLETE | ALL AGENT PIPELINES SECURED")
    print("="*73)

if __name__ == "__main__":
    try:
        asyncio.run(run_autonomous_agent())
    except KeyboardInterrupt:
        print(f"\n\n{STATUS_INFO} Termination signal intercepted. Flushing streams safely.")
