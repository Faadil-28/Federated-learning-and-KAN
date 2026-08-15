import time
import tracemalloc
import psutil
import os
import requests
import subprocess

BASE_URL = "http://127.0.0.1:8000/api"
TOKEN = None

def print_header(title):
    print("\n" + "="*65)
    print(f"[*] {title}")
    print("="*65)

def track_performance(func, name, req_type, *args, **kwargs):
    print(f"\n[{req_type}] {name} ...")
    
    # Start tracking
    tracemalloc.start()
    start_time = time.perf_counter()
    process = psutil.Process(os.getpid())
    mem_before = process.memory_info().rss
    
    # Execute function
    result = func(*args, **kwargs)
    
    # End tracking
    end_time = time.perf_counter()
    mem_after = process.memory_info().rss
    
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    # Calculate metrics
    time_taken_ms = (end_time - start_time) * 1000
    mem_diff_kb = (mem_after - mem_before) / 1024
    peak_kb = peak / 1024
    
    print("-" * 50)
    print(f"   Time Taken    : {time_taken_ms:,.2f} ms")
    print(f"   OS RAM Delta  : {mem_diff_kb:+,.2f} KB (Physical Memory)")
    print(f"   Peak Python   : {peak_kb:,.2f} KB (Heap Allocation)")
    
    if isinstance(result, requests.Response):
        print(f"   Status Code   : {result.status_code}")
        if result.status_code >= 400:
            print(f"   Error         : {result.text}")
    print("-" * 50)
    
    return result, {
        "time_ms": time_taken_ms,
        "ram_kb": mem_diff_kb,
        "peak_kb": peak_kb
    }

def do_login():
    global TOKEN
    payload = {"username": "admin", "password": "admin123"}
    resp, _ = track_performance(
        requests.post, 
        "Authentication (Login to System)", 
        "POST",
        f"{BASE_URL}/auth/login", 
        json=payload
    )
    if resp.status_code == 200:
        TOKEN = resp.json().get("access_token")
        print("[OK] Successfully logged in as admin.")
    else:
        print("[FAIL] Login failed. Is the backend server running on port 8000?")
        exit(1)

def do_get_metrics():
    headers = {"Authorization": f"Bearer {TOKEN}"}
    resp, _ = track_performance(
        requests.get,
        "Fetch Model Metrics (MLP & KAN comparison)",
        "GET",
        f"{BASE_URL}/bank-metrics",
        headers=headers
    )

def do_predict():
    headers = {"Authorization": f"Bearer {TOKEN}"}
    # Example generic feature array matching the 23 features of Taiwan Credit Dataset
    payload = {
        "customer_id": "999",
        "customer_name": "Test Profiling User",
        "features": {
            "LIMIT_BAL": 50000, "SEX": 2, "EDUCATION": 2, "MARRIAGE": 1, "AGE": 35,
            "PAY_1": 0, "PAY_2": 0, "PAY_3": -1, "PAY_4": -1, "PAY_5": 0, "PAY_6": 0,
            "BILL_AMT1": 3000, "BILL_AMT2": 2800, "BILL_AMT3": 2500, "BILL_AMT4": 2200, "BILL_AMT5": 1900, "BILL_AMT6": 1600,
            "PAY_AMT1": 2000, "PAY_AMT2": 1900, "PAY_AMT3": 1800, "PAY_AMT4": 1700, "PAY_AMT5": 1600, "PAY_AMT6": 1500
        }
    }
    resp, _ = track_performance(
        requests.post,
        "Model Inference (Run predictions across all Banks)",
        "POST",
        f"{BASE_URL}/predict",
        json=payload,
        headers=headers
    )

def do_send_message():
    headers = {"Authorization": f"Bearer {TOKEN}"}
    payload = {
        "customer_name": "Test Profiling User",
        "bank_id": "A",
        "subject": "Performance Alert ⚠️",
        "body": "This is an automated test message to benchmark the database POST performance.",
        "risk_level": "Medium",
        "model_source": "GLOBAL KAN"
    }
    resp, _ = track_performance(
        requests.post,
        "Send Customer Message (Save to DB)",
        "POST",
        f"{BASE_URL}/messages",
        json=payload,
        headers=headers
    )

def do_get_messages():
    headers = {"Authorization": f"Bearer {TOKEN}"}
    resp, _ = track_performance(
        requests.get,
        "Retrieve Message History",
        "GET",
        f"{BASE_URL}/messages",
        headers=headers
    )

def do_profile_models_direct():
    print_header("Direct Neural Network Profiling (MLP vs KAN Isolated)")
    try:
        import torch
        import numpy as np
        from backend.services.model_service import model_service
        
        print("Loading models into memory...")
        model_service.initialize()
        kan = model_service.global_models.get("KAN")
        mlp = model_service.global_models.get("MLP")
        
        if not kan or not mlp:
            print("   [FAIL] PyTorch global models (MLP/KAN) are not loaded in the current mode.")
            return

        dummy_tensor = torch.FloatTensor(np.zeros((1, 23)))
        
        _, mlp_metrics = track_performance(
            mlp,
            "Isolated Inference: FedAvg MLP",
            "MODEL",
            dummy_tensor
        )

        _, kan_metrics = track_performance(
            kan,
            "Isolated Inference: FedAvg KAN",
            "MODEL",
            dummy_tensor
        )

        # Print Comparison Table
        print("\n" + "="*65)
        print("[*] MLP vs KAN Direct Comparison Table")
        print("="*65)
        print(f"{'Metric':<25} | {'FedAvg MLP':<15} | {'FedAvg KAN':<15}")
        print("-" * 65)
        print(f"{'Inference Time (ms)':<25} | {mlp_metrics['time_ms']:>10.2f} ms   | {kan_metrics['time_ms']:>10.2f} ms")
        print(f"{'Peak Heap Memory (KB)':<25} | {mlp_metrics['peak_kb']:>10.2f} KB   | {kan_metrics['peak_kb']:>10.2f} KB")
        print(f"{'OS RAM Delta (KB)':<25} | {mlp_metrics['ram_kb']:>10.2f} KB   | {kan_metrics['ram_kb']:>10.2f} KB")
        print("="*65)
    except Exception as e:
        print(f"   [FAIL] Could not run direct model profiling: {e}")
def do_run_pytest():
    print_header("Automated Test Suite (pytest)")
    try:
        subprocess.run(["pytest", "tests/", "-v", "--disable-warnings"], check=False)
    except FileNotFoundError:
        print("\n[FAIL] pytest is not installed or not in PATH.")

if __name__ == "__main__":
    print_header("FedBankAI - Comprehensive Performance & Memory Profiler")
    print("This script acts like a high-level valgrind, showing exact memory allocations")
    print("and millisecond-level latency for model inference and API endpoints.\n")
    
    try:
        do_login()
        do_profile_models_direct()
        do_get_metrics()
        do_predict()
        do_send_message()
        do_get_messages()
        do_run_pytest()
        print("\n[OK] Profiling & Testing complete.")
    except requests.exceptions.ConnectionError:
        print("\n[FAIL] Connection Error: Ensure your FastAPI backend (run.py) is running on port 8000 first!")
