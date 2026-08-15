# Performance Profiling & Testing (`test.py`)

The `test.py` script acts as a high-level performance and memory profiler (similar in concept to Valgrind, but tailored specifically for Python API interactions and Model Inference tracking). 

It systematically measures exactly how long each backend model and endpoint takes to respond, along with detailed RAM usage data, presenting it in an easy-to-understand console format.

---

## 📦 Modules & Libraries Used

The script utilizes the following libraries to achieve accurate, multi-layered profiling:

### 1. `time` (Built-in Python Library)
- **Purpose**: Used for high-precision latency tracking.
- **How it's used**: We use `time.perf_counter()` to start a highly accurate stopwatch before the request fires and stop it right after. This calculates the exact millisecond (`ms`) latency of GET/POST requests and model inference times.

### 2. `tracemalloc` (Built-in Python Library)
- **Purpose**: A robust memory tracking tool for analyzing Python's heap.
- **How it's used**: It traces memory blocks allocated internally by Python during the execution of each request. This allows us to calculate the **Peak Python Allocation (Heap)**, ensuring we understand the absolute maximum memory footprint of the data processing (very similar to Valgrind's heap tracking).

### 3. `psutil` (Third-party: `pip install psutil`)
- **Purpose**: Cross-platform process and system monitoring.
- **How it's used**: While `tracemalloc` looks at Python's internal heap, `psutil` looks at the Operating System. We use it to calculate the **OS RAM Delta** (Resident Set Size). This shows exactly how much physical physical memory the script consumed on your machine during the function.

### 4. `requests` (Third-party: `pip install requests`)
- **Purpose**: Handles the actual HTTP communication with the server.
- **How it's used**: It automates the sending of GET and POST requests to the FastAPI backend, bypassing the browser. It also programmatically handles the JWT authentication flow required by our secure federated system.

### 5. `os` (Built-in Python Library)
- **Purpose**: System-level operations.
- **How it's used**: Used to fetch the current Process ID (`os.getpid()`) of the running test script, which is then fed into `psutil` to isolate our specific memory footprint from the rest of your computer.

---

## 🚀 How to Run

1. Ensure your backend server is running in a separate terminal:
   ```bash
   python run.py
   ```
2. In a new terminal, run the profiling script:
   ```bash
   python test.py
   ```
3. Read the nicely formatted console output detailing the exact milliseconds taken by models to predict data, and how much KB of memory was allocated to send and retrieve messages!
