# Network VAPT Project

**Date:** 27 December 2026

## Project Overview

I will perform a network-based Vulnerability Assessment and Penetration Testing (VAPT) exercise and prepare a detailed report.

### Lab Setup

- **Attacker Machine:** Kali Linux
- **Target Machine:** Metasploitable 2 (running in VirtualBox)

### IP Address Details

| Machine | IP Address |
|---|---|
| Kali Linux (Attacker) | `192.168.1.10` (may change depending on the network connection) |
| Metasploitable 2 (Target) | `192.168.56.101` |

**Note:** These IP addresses belong to different networks.

## Project Plan

I will first perform the assessment manually to understand the process. After completing the manual assessment, I will develop a Python automation script to automate selected tasks.

**Planned Duration:** 1 Week

## Task 1 – 28 December 2026

**Objective:** Identify and manually validate a known FTP vulnerability on the target machine.

### 1. Service Discovery

First, I scanned the target machine to identify running services and their versions.

**Command:**
```bash
nmap -sV -p 21 <target-ip>
```

**Findings:**

| Detail | Result |
|---|---|
| Service | FTP |
| Port | 21/tcp |
| Service version | vsftpd 2.3.4 |
| Port status | Open |

After identifying the FTP service and version, I researched known vulnerabilities associated with vsftpd 2.3.4.

### 2. Vulnerability Research

I identified a known backdoor vulnerability:

- **CVE:** CVE-2011-2523
- **Affected software:** Trojaned vsftpd 2.3.4 distribution
- **Vulnerability type:** Unauthenticated Remote Command Execution (RCE)
- **Impact:** An attacker can obtain remote command execution with root privileges.

### 3. Automated Vulnerability Detection

I used an Nmap NSE script to check whether the target was affected by the known backdoor.

**Command:**
```bash
nmap --script ftp-vsftpd-backdoor -p 21 192.168.56.101
```

**Result:**

- Port 21/tcp: Open
- Service: FTP
- Detected version: vsftpd 2.3.4
- Nmap vulnerability status: VULNERABLE
- CVE: CVE-2011-2523
- Exploit result: `uid=0(root) gid=0(root)`

The Nmap result indicated that the target was vulnerable and that the backdoor could provide root-level command execution.

### 4. Manual Vulnerability Validation

I did not want to depend only on automated scanning. I wanted to understand and manually validate how the vulnerability worked.

I connected to the FTP service and entered a username ending with the special characters `:)`.

This triggered the existing backdoor in the compromised vsftpd software.

I then used Netcat to connect to the backdoor listener on TCP port 6200.

**Connection command:**
```bash
nc -vn 192.168.56.101 6200
```

After establishing the connection, I obtained a shell on the target machine.

To improve shell interaction, I used:

```bash
python -c "import pty; pty.spawn('/bin/bash')"
```

### 5. Evidence and Validation

I verified that the shell was running on the Metasploitable target machine.

I executed the following command:

```bash
id
```

**Output:**
```text
uid=0(root) gid=0(root)
```

This confirmed that I had obtained root-level access to the target machine without providing valid FTP credentials.

### 6. Security Impact

The vulnerability allows an unauthenticated remote attacker to trigger the hidden backdoor and execute commands on the affected machine.

Potential impact includes:

- Unauthorised remote access.
- Root-level privileges.
- Complete compromise of the affected machine.
- Potential access to sensitive files and system resources.

### 7. Remediation

- Remove the compromised vsftpd installation.
- Install software from a trusted and verified source.
- Verify software integrity using cryptographic signatures and checksums.
- Update to a trusted, supported version.
- Restrict FTP access to authorised systems.
- Monitor unexpected listening ports and suspicious processes.

### 8. Learning Outcomes

During this task, I learned:

1. How to identify FTP services and their versions using Nmap.
2. How to research known vulnerabilities using CVE references.
3. How Nmap NSE scripts help detect known vulnerabilities.
4. How the vsftpd 2.3.4 backdoor is triggered.
5. How Netcat can establish a connection to a listening TCP port.
6. How to distinguish automated vulnerability detection from manual validation.
7. How a software supply-chain compromise can introduce malicious code into legitimate software.

### 9. Task Status

**Goal:** Complete the first manual vulnerability assessment and document the results.

**Status:** Completed.

**Key achievement:** Successfully identified and manually validated CVE-2011-2523 in the isolated Metasploitable lab and confirmed root-level access.

---

*Note: The backdoor was already present in the compromised vsftpd distribution. My testing triggered and validated the existing backdoor; I did not create it.*

# Task 2 – 29 December 2026

**Objective:** Identify and manually assess an SMB vulnerability.

1. Identify SMB services running on the target.
2. Identify SMB ports (139 and 445).
3. Find the SMB service version.
4. Research known vulnerabilities (CVEs) for the identified version.
5. Manually validate one vulnerability in the isolated lab.
6. Collect evidence and document the findings.

**Status:** Not Started
