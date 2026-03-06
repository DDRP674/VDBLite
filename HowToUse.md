## How To Use

**Run it as a subprocess**  
  
```python
process = subprocess.Popen(
    ["ltm_server.exe"],
    stdin=subprocess.PIPE, 
    stdout=subprocess.PIPE, 
    stderr=subprocess.PIPE, 
    universal_newlines=True  
)
```

Use an extra thread to send the maintain signal every 5 seconds:  
```python
def maintain_thread():
    while True:
        with lock:
            process.stdin.write(stdin_input({"func_name": "maintain", "kwargs": {}})) 
            process.stdin.flush()
            output = output_queue.get()
            print(output)
        time.sleep(5)
```

See "./simulation_of_client.py" for a demonstration.
  
Every input goes through "stdin", and every output goes through "stdout", including potential errors.  

### Behaviors:

 - This database maintains text, vector corresponding to text, and an id. The id starts from 0.
   
 - There is a tricky behavior:   
    **The server requires a "maintain" signal every 5 seconds, sent by another thread. If there are no "maintain" signal in 10 seconds, the server will stop automatically, with all the data saved.**  
    This design seems stupid. It is just for properly exit the server when the client using it is killed such that it cannot stop the server by stop signal.  
  
 - When the server is prepared, it will send:  
 ```json
 {"signal": "ready"}
 ```

 - When the server stops, it will send:
 ```json
 {"signal": "exit"}
 ```
  
 - The output will always have #STDOUT# on both sides (e.g. #STDOUT#{"func_name": "insert", "result": "ok"}#STDOUT#), which is for the client to easily parse the output.  

 - Dump the input json object before sending it to the server. **Please don't have "\n" in the dumped json.** Load the output json object after receiving it from the server.  

 - **Every input to the server will have exactly one input from the server.**  

### Supported Operations:

#### Insert
  
Insert a text to the largest (latest) id.  
  
Input:  
```json
{"func_name": "insert", "kwargs": {"text": ""}}
```
  
Output:  
```json
{"func_name": "insert", "result": "ok"}
```
  
#### Insert with reduce
  
Insert a text, but if the database reaches the maximum size, it will delete the data with the smallest id until the database size is less than the maximum size, and then insert the new data to the largest id.  
  
Input:
```json
{"func_name": "insert_with_reduce", "kwargs": {"text": ""}}
```

Output:  
```json
{"func_name": "insert_with_reduce", "result": "ok"}
```

#### Insert with reduce without repeat

Search if the text is already in the database. If it is in it already, it does nothing. Otherwise, it insert the text, but if the database reaches the maximum size, it will delete the data with the smallest id until the size of the database is under the maximum size, and then insert the new data to the largest id.  
P.S. Set the maximum size in **line 13** or **line 170** of "ltm_server.py".

Input
```json
{"func_name": "insert_with_reduce_without_repeat", "kwargs": {"text": ""}}
```

Output
```json
{"func_name": "insert_with_reduce_without_repeat", "result": "ok"}
```

#### Search

Linearly search the vector, return k most similar data that the similarity is larger than the threshold. If there's not enough, output everything it has.  
I didn't do the HNSW searching, sorry about that.  
  
Input   
```json
{"func_name": "search", "kwargs": {"text": "", "k": int, "threshold": 0.0}}
```
  
Output  
```json
{"func_name": "search", "result": [{"content": "", "similarity": float, "id": int}]}
```

#### Get Size

Get how many data are there currently in the database.  
  
Input  
```json
{"func_name": "get_size"}
```
  
Output  
```json
{"func_name": "get_size", "result": int}
```
  
#### Get Text by ID

Get the text of the corresponding id. If it does not exist, return an empty string.  
  
Input  
```json
{"func_name": "get_text_by_id", "kwargs": {"id": int}}
```
 
Output  
```json
{"func_name": "get_text_by_id", "result": "text"}
```

#### Get ID by Text

Get the id of a corresponding text. Return -1 if it doesn't exist.  
  
Input  
```json
{"func_name": "get_id_by_text", "kwargs": {"text": ""}}
```

Output
```json
{"func_name": "get_id_by_text", "result": id}
```

#### Delete

Delete a data correspond to an ID. It does nothing if theres no such data.  
  
Input  
```json
{"func_name": "delete", "kwargs": {"id": int}}
```
  
Output  
```json
{"func_name": "delete", "result": "ok"}
```
  
#### Update
  
Change the text and vector corresponding to a given ID to a new one.  
  
Input  
```json
{"func_name": "update", "kwargs": {"id": int, "text": ""}}
```
  
Output  
```json
{"func_name": "update", "result": "ok"}
```

#### Reduce

Delete n data with the smallest id. If there are not enough data, delete everything. If n is not positive, do nothing.  

Input  
```json
{"func_name": "reduce", "kwargs": {"n": int}}
```

Output  
```json
{"func_name": "reduce", "result": "ok"}
```

#### Maintain

Keeps the server running. If the server does not receive this signal for 10 seconds, it will stop automatically. Make sure to send this signal every 5 seconds in an extra thread.

Input  
```json
{"func_name": "maintain"} 
```
  
Output  
```json
{"func_name": "maintain", "result": "ok"}
```

#### Stop

Safely stop the server.

Input  
```json
{"func_name": "stop"}  
```

Output  
```json
{"signal": "exit"}
```
  
#### Error

If an error occurs, the server will send an error message instead of an output, to ensure exactly one output for each input.
  
Error message format: 
```json
{"status": "error", "info": str}
```