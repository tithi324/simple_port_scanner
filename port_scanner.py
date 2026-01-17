#!/usr/bin/env python3
"""
Simple Port Scanner
Scans a range of ports on a given host to check which ones are open.
"""

import socket
import argparse
import sys
from datetime import datetime


def scan_port(host, port, timeout=1):
    """
    Attempt to connect to a specific port on the host.
    
    Args:
        host: Target hostname or IP address
        port: Port number to scan
        timeout: Connection timeout in seconds
    
    Returns:
        True if port is open, False otherwise
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except socket.gaierror:
        print(f"Error: Could not resolve hostname '{host}'")
        sys.exit(1)
    except socket.error:
        return False


def main():
    parser = argparse.ArgumentParser(
        description='Simple port scanner to check open ports on a host',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python port_scanner.py -H 192.168.1.1 -p 1-1000
  python port_scanner.py --host example.com --ports 80-443
  python port_scanner.py -H localhost -p 20-100
        """
    )
    
    parser.add_argument(
        '-H', '--host',
        required=True,
        help='Target host (IP address or hostname)'
    )
    
    parser.add_argument(
        '-p', '--ports',
        required=True,
        help='Port range to scan (e.g., 1-1000 or 80-443)'
    )
    
    parser.add_argument(
        '-t', '--timeout',
        type=float,
        default=1.0,
        help='Connection timeout in seconds (default: 1.0)'
    )
    
    args = parser.parse_args()
    
    # Parse port range
    try:
        port_range = args.ports.split('-')
        if len(port_range) != 2:
            print("Error: Port range must be in format 'start-end' (e.g., 1-1000)")
            sys.exit(1)
        
        start_port = int(port_range[0])
        end_port = int(port_range[1])
        
        if start_port < 1 or end_port > 65535 or start_port > end_port:
            print("Error: Invalid port range. Ports must be between 1-65535 and start <= end")
            sys.exit(1)
    except ValueError:
        print("Error: Port range must contain valid integers")
        sys.exit(1)
    
    # Display scan information
    print("=" * 60)
    print(f"Simple Port Scanner")
    print("=" * 60)
    print(f"Target Host: {args.host}")
    print(f"Port Range: {start_port}-{end_port}")
    print(f"Timeout: {args.timeout}s")
    print(f"Scan started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print()
    
    # Scan ports
    open_ports = []
    total_ports = end_port - start_port + 1
    
    print(f"Scanning {total_ports} ports...")
    print()
    
    for port in range(start_port, end_port + 1):
        if scan_port(args.host, port, args.timeout):
            print(f"[+] Port {port} is OPEN")
            open_ports.append(port)
    
    # Display results
    print()
    print("=" * 60)
    print("Scan Complete")
    print("=" * 60)
    print(f"Total ports scanned: {total_ports}")
    print(f"Open ports found: {len(open_ports)}")
    
    if open_ports:
        print(f"Open ports: {', '.join(map(str, open_ports))}")
    else:
        print("No open ports found in the specified range")
    
    print(f"Scan finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)


if __name__ == "__main__":
    main()
