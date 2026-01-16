# Windows System Health Monitor (CLI Tool)

## Problem Statement

On Windows systems, users often need to open Task Manager repeatedly to check CPU usage, memory usage, and disk usage. This process is time-consuming and inconvenient, especially for quick system health checks.

This command-line tool solves the problem by providing real-time system resource information directly from the terminal.

## How To Run The Program

### Step 1: Install Python

Check installation:

```bash
python --version
```

### Step 2: Run Program

Open Command Prompt inside project folder:

```bash
python system_health_monitor.py
```

## Output Information
The program displays:
- CPU Usage Percentage
- RAM Usage
- Disk Usage
- System Information

## Design Decisions
- Used only Python standard libraries (`os`, `shutil`, `platform`, `time`)
- Used Windows WMIC commands to fetch CPU and memory usage.
- Modular functions improve readability and maintenance.
- CLI interface keeps program lightweight.
- Error-free execution without external dependencies.

## Assumptions
- Program runs on Windows OS.
- Python is installed.
- User has basic terminal access.

## Advantages
- Fast execution.
- Lightweight.
- No external packages.
- Works offline.
- Easy to extend.