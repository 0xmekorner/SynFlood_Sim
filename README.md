# SYN Flood Simulator

## Project overview

This project models TCP connection handling and the resource-exhaustion concept behind a SYN flood.

The simulator maintains:

- A queue of pending connections.
- A set of established connections.
- A fixed backlog size.

It demonstrates normal TCP behavior and then sends simulated SYN requests until the backlog is full.




- `main.py` - complete simulator.


```bash
python main.py
```

The program automatically runs both the normal-connection example and the simulated flood.
