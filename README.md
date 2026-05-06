<div align="center">

# 🛡️ Linux eBPF Security Tracer

**Kernel-level process monitoring built with eBPF and Python.**  
Hooks directly into the Linux kernel to trace every process execution in real-time — catching threats that user-space tools miss.

![eBPF](https://img.shields.io/badge/eBPF-Kernel--Level-FF6B35?style=for-the-badge&logo=linux&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Kali-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![BCC](https://img.shields.io/badge/BCC-bpfcc--tools-4EAA25?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-9B59B6?style=for-the-badge)

</div>

---

## 📌 Overview

This tracer runs in **kernel space**, attaching probes directly to `sys_enter_execve`. Unlike user-space monitoring tools that rely on polling, every process spawn is captured the instant it hits the kernel — before it can be hidden by rootkits or user-space evasion.

```
[ Process Spawned ] → [ sys_enter_execve ] → [ eBPF Hook ] → [ Python Consumer ] → [ Alert ]
```

| Capability | Detail |
|---|---|
| **Trace target** | `sys_enter_execve` — every new process, no exceptions |
| **Privilege tracking** | UID 0 executions flagged immediately |
| **Path resolution** | Full absolute binary path — detects Living off the Land attacks |
| **Noise filtering** | Desktop environment noise suppressed by default |
| **Performance** | Kernel-native eBPF — near-zero overhead |

---

## ✨ Features

- ⚡ **Kernel-Level Tracing** — Hooks into `sys_enter_execve` for complete visibility into every process spawned on the system
- 👤 **Privilege Monitoring** — Tracks UIDs in real-time; root-level executions (`UID 0`) are flagged instantly
- 🔍 **Path Resolution** — Captures absolute binary paths to expose Living off the Land (LotL) techniques
- 🔇 **Noise Filtering** — Built-in suppression of desktop background processes so alerts stay high-signal
- 📊 **Real-Time Output** — Events stream to terminal with timestamps, PIDs, UIDs, and binary paths
- 🪶 **Near-Zero Overhead** — eBPF runs JIT-compiled inside the kernel; no polling, no heavy agents

---

## 🔬 How It Works

eBPF allows sandboxed programs to run **inside the Linux kernel** without modifying kernel source or loading kernel modules.

```
User Space                          Kernel Space
────────────────────────────────────────────────────
Python (BCC)         ──────────►   eBPF Program (C)
│                                  │
│  1. Compile + load                │  Attached to sys_enter_execve
│  2. Read events  ◄── ring buf ───  │  Fires on every execve() call
│  3. Filter + print                │  Captures: PID, UID, binary path
▼                                  │
Terminal output                    (verified safe by kernel verifier)
```

1. The Python script compiles a small **C program at runtime** using BCC
2. That C program is loaded into the kernel as **verified eBPF bytecode** — it cannot crash the system
3. It attaches to `sys_enter_execve`, firing on every process spawn
4. Events flow via a **perf ring buffer** to the Python consumer
5. Python applies filtering logic and prints structured output

---

## 🛠️ Prerequisites

Requires the BPF Compiler Collection (BCC) and Linux kernel headers.

```bash
sudo apt update
sudo apt install -y bpfcc-tools libbpfcc-dev linux-headers-$(uname -r)
```

> Tested on Kali Linux (kernel 6.x). Works on any Debian/Ubuntu-based distro with a 5.4+ kernel.

---

## ⚙️ Installation

**1. Clone the repository**
```bash
git clone https://github.com/Sudo-Creator/ebpf-security-tracer.git
cd ebpf-security-tracer
```

**2. Verify eBPF support**
```bash
uname -r
ls /sys/kernel/debug/tracing/events/syscalls/sys_enter_execve
```

---

## 💻 Usage

> ⚠️ **Root required** — eBPF programs must be loaded by a privileged user.

```bash
sudo python3 tracer.py
```

**Example output:**
```
[*] eBPF Security Tracer running. Ctrl+C to stop.
[*] Filtering desktop noise. Only security-relevant events shown.

TIME         PID     UID     BINARY
10:42:31     4821    1000    /usr/bin/curl
10:42:33     4822    0       /usr/bin/wget         ← ROOT EXECUTION
10:42:41     4830    1000    /bin/bash
10:42:55     4901    0       /usr/sbin/useradd     ← ROOT EXECUTION
```

> 💡 **Tip:** If you see `ModuleNotFoundError: No module named 'bcc'`, use the system Python explicitly:
> ```bash
> /usr/bin/python3 tracer.py
> ```

---

## 🎯 Detection Use Cases

| Threat | How This Tool Catches It |
|---|---|
| Living off the Land (LotL) | Full binary path reveals abuse of legitimate tools (`curl`, `wget`, `bash`) |
| Privilege Escalation | UID 0 executions flagged in real-time |
| Reverse Shell Activity | Unexpected `bash`/`sh`/`nc` spawns detected immediately |
| Persistence Mechanisms | Cron-spawned processes captured with path and PID context |
| Malware Execution | Every `execve()` call captured — no hiding from kernel-level hooks |

---

## 📁 Project Structure

```
ebpf-security-tracer/
├── assets/             # Screenshots and architecture diagrams
├── bpf_program.c       # Kernel-side eBPF logic (C)
├── tracer.py           # User-space Python loader and event consumer
├── requirements.txt    # Dependency notes
├── LICENSE             # MIT License
└── README.md
```

---

## ⚠️ Security & Legal Notice

This tool is intended for **authorized security monitoring, research, and education only.**

- Only run on systems you own or have **explicit written permission** to monitor
- eBPF programs run in kernel space — always review code before loading untrusted eBPF programs
- This tool does **not** persist data or send events over the network — all output is local

---

## 📚 Further Reading

- [eBPF.io — Official Documentation](https://ebpf.io/what-is-ebpf/)
- [BCC Reference Guide](https://github.com/iovisor/bcc/blob/master/docs/reference_guide.md)
- [Linux Tracepoints](https://www.kernel.org/doc/html/latest/trace/tracepoints.html)

---

## 📃 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

**Built on Kali Linux · Kernel-level visibility · eBPF + Python + BCC**

</div>
