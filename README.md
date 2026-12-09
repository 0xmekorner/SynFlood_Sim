### **SYN Flood Questions**

| # | Question | Answer |
|---|----------|--------|
| 4 | **What library did you use?** | Scapy - specifically `sendp()` for raw packet injection and `IP/TCP` layers to craft SYN flags without OS interference. |
| 5 | **How does a SYN flood exhaust connections?** | The victim sends SYN packets but never completes the handshake (no ACK). This fills the half-open connection queue, blocking legitimate traffic - it's a resource exhaustion attack at Layer 4. |

---