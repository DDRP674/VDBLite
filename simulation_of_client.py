import json, queue, uuid
import subprocess
import threading
import time

#=====================================================

lock = threading.Lock()

def stdout_decode(message: str) -> dict: 
    if message.startswith("#STDOUT#") and message.endswith("#STDOUT#"): return json.loads(message[8:-8])
    return {}

def stdin_input(json_obj: dict) -> str: return json.dumps(json_obj).replace("\n", "")+"\n"

process = subprocess.Popen(
    # ["python", "./server_lib.py"], # Use this command if using python to test.
    ["ltm_server.exe"],
    stdin=subprocess.PIPE, 
    stdout=subprocess.PIPE, 
    stderr=subprocess.PIPE, 
    universal_newlines=True  
)

#=====================================================

output_queue = queue.Queue()
def output_thread():
    while True:
        output = process.stdout.readline().strip()
        output_dict = stdout_decode(output)
        if output_dict: output_queue.put(output_dict)
threading.Thread(target=output_thread, daemon=True).start()

#=====================================================

def maintain_thread():
    while True:
        with lock:
            try:
                process.stdin.write(stdin_input({"func_name": "maintain", "kwargs": {}})) 
                process.stdin.flush()
            except: break
            output = output_queue.get()
            print(output)
        time.sleep(5)

#=====================================================

# Get the ready signal before inputting anything
while True:
    output = output_queue.get()
    if output == {"signal": "ready"}: break

# Activate the Maintain thread only after the server is ready.
threading.Thread(target=maintain_thread, daemon=True).start() 

#=====================================================

N = int(input("How much vectors do you want to insert:").strip())
print("Test Starts...")
start = time.time()
for i in range(N):
    process.stdin.write(stdin_input({"func_name": "insert_with_reduce_without_repeat", "kwargs": {"text": str(uuid.uuid4())}})) 
    process.stdin.flush()
    output = output_queue.get()
    # if output: print(f"Server Output: {output}")

print(f"Time of insertion of {N} vectors: {time.time()-start}")

#=====================================================

a = "今天天气很好"
b = "The weather is good today."
c = "今日は天気が良いです"
d = "我爱吃苹果"

cmds = [
    ("get_size", {}),
    ("search", {"text": d, "k": 5, "threshold": 0.0}),
    ("get_text_by_id", {"id": 2}),
    ("get_id_by_text", {"text": a}),
    ("reduce", {"n": 1}),
    ("delete", {"id": 2}),
    ("update", {"id": 3, "text": "yeah"}),
    ("stop", {})
]

for func_name, kwargs in cmds:
    with lock:
        print(func_name, kwargs)
        start = time.time()
        process.stdin.write(stdin_input({"func_name": func_name, "kwargs": kwargs}))
        process.stdin.flush()  
        output = output_queue.get()
        if output: print(f"Server Output: {output}")
        print(f"Time consumption: {time.time()-start}")

input("Test Terminates.")

    