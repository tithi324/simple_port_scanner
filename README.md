# Simple Port Scanner

A lightweight Python port scanner that checks for open ports on a target host. No external dependencies required - uses only Python's standard library.

## Features

- 🎯 Scan any host (IP address or hostname)
- 🔢 Customizable port range
- ⚡ Adjustable timeout settings
- 📊 Clean terminal output
- 🚫 No external dependencies

## Requirements

- Python 3.x (no additional packages needed)

## Installation

1. Clone or download this repository
2. Navigate to the directory:
```bash
cd simple_port_scanner
```

That's it! No pip install required.

## Usage

### Basic Syntax

```bash
python port_scanner.py -H <host> -p <port-range>
```

### Command-Line Arguments

| Argument | Short | Required | Description | Example |
|----------|-------|----------|-------------|---------|
| `--host` | `-H` | Yes | Target hostname or IP address | `192.168.1.1` or `example.com` |
| `--ports` | `-p` | Yes | Port range to scan (format: start-end) | `1-1000` or `80-443` |
| `--timeout` | `-t` | No | Connection timeout in seconds (default: 1.0) | `0.5` or `2.0` |

### Examples

**Scan localhost for common ports:**
```bash
python port_scanner.py -H localhost -p 1-1000
```

**Scan a specific IP address:**
```bash
python port_scanner.py -H 192.168.1.1 -p 20-100
```

**Scan a domain with custom timeout:**
```bash
python port_scanner.py -H scanme.nmap.org -p 1-1000 -t 0.5
```

**Scan common web ports:**
```bash
python port_scanner.py -H example.com -p 80-443
```

## Sample Output

```
============================================================
Simple Port Scanner
============================================================
Target Host: scanme.nmap.org
Port Range: 1-1000
Timeout: 1.0s
Scan started at: 2026-01-18 01:41:51
============================================================

Scanning 1000 ports...

[+] Port 22 is OPEN
[+] Port 80 is OPEN

============================================================
Scan Complete
============================================================
Total ports scanned: 1000
Open ports found: 2
Open ports: 22, 80
Scan finished at: 2026-01-18 01:42:15
============================================================
```

## How It Works

The scanner uses Python's `socket` library to attempt TCP connections to each port in the specified range:

1. Creates a socket connection for each port
2. Attempts to connect with the specified timeout
3. Reports ports where connection succeeds (port is open)
4. Closes the socket and moves to the next port

## Notes

- **Scanning speed**: Adjust the timeout (`-t`) to balance between speed and accuracy. Lower timeouts are faster but may miss some open ports.
- **Interrupting scans**: Press `Ctrl+C` to stop a scan in progress
- **Legal notice**: Only scan hosts you own or have explicit permission to scan. Unauthorized port scanning may be illegal in your jurisdiction.
- **Firewall considerations**: Some firewalls may block or rate-limit connection attempts

## Common Port Ranges

- **Well-known ports**: 1-1023
- **Registered ports**: 1024-49151
- **Dynamic/private ports**: 49152-65535
- **Common services**: 20-100 (FTP, SSH, HTTP, etc.)

## Troubleshooting

**"Could not resolve hostname" error:**
- Check that the hostname is spelled correctly
- Verify you have internet connectivity
- Try using an IP address instead

**No open ports found:**
- The host may have a firewall blocking connections
- Try increasing the timeout with `-t 2.0` or higher
- Verify the host is reachable (try `ping` first)

**Scan is too slow:**
- Reduce the timeout with `-t 0.5`
- Scan a smaller port range
- Note that some hosts may intentionally slow down responses

## License

This is a simple educational tool. Use responsibly and only on systems you own or have permission to scan.
