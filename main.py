from collections import deque

class TcpServerSimulator:
    def __init__(self, backlog=5):
        self.backlog = backlog
        self.pending = deque()
        self.established = set()

    def receive_syn(self, client_id):
        if len(self.pending) >= self.backlog:
            print(f"SYN from {client_id}: DROPPED (backlog full)")
            return

        self.pending.append(client_id)
        print(f"SYN from {client_id}: queued -> SYN-ACK")

    def receive_ack(self, client_id):
        if client_id in self.pending:
            self.pending.remove(client_id)
            self.established.add(client_id)
            print(f"ACK from {client_id}: connection established")
        else:
            print(f"ACK from {client_id}: no pending SYN")

    def show_status(self):
        print(f"\nBacklog usage: {len(self.pending)}/{self.backlog}")
        print(f"Pending: {list(self.pending)}")
        print(f"Established: {list(self.established)}")

def demo_normal():
    print("=== Normal TCP behavior ===")
    server = TcpServerSimulator(backlog=3)
    server.receive_syn("client-1")
    server.receive_ack("client-1")
    server.show_status()

def demo_flood():
    print("\n=== Simulated SYN flood ===")
    server = TcpServerSimulator(backlog=3)

    for index in range(1, 8):
        server.receive_syn(f"simulated-{index}")

    server.show_status()

if __name__ == "__main__":
    demo_normal()
    demo_flood()
