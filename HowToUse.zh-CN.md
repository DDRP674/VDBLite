## 如何使用
 
**使用subprocess运行它**  
  
```python
process = subprocess.Popen(
    ["ltm_server.exe"],
    stdin=subprocess.PIPE, 
    stdout=subprocess.PIPE, 
    stderr=subprocess.PIPE, 
    universal_newlines=True  
)
```

使用一个额外的线程，每5秒发送一次maintain信号：  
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

可参考"./simulation_of_client.py"
  
每一次向服务端的输入都会有且仅有一次输出。异常的输出也属于输出。  

### Behaviors:

 - 这个数据库存储文本、文本的向量和一个id。id从0开始。
   
 - 有一个比较石的机制：
    **服务端需要另一个线程每5秒发送一次"maintain"信号。如果10秒内没有"maintain"信号，服务端将自动停止，所有数据将被保存。**  
    这是为了在客户端被杀死时服务端仍然能正常退出。
  
 - 服务端准备就绪时，它将发送：
 ```json
 {"signal": "ready"}
 ```

 - 当服务端停止时，它将发送:
 ```json
 {"signal": "exit"}
 ```
  
 - 服务端的输出一定会有 #STDOUT#在两边（例如#STDOUT#{"func_name": "insert", "result": "ok"}#STDOUT#），这是为了和服务端的调试信息区分开。

 - 在将指令的json对象输入进服务端之前，请先dump它成字符串。**请确保dump后的json字符串中没有"\n"**。在从服务端接收输出后，请再load成json对象。
  
 - **每个输入都会有且仅有一个输出**

### 支持的操作

#### 插入
  
插入一个文本到最大的（最新的）id。  
  
Input:  
```json
{"func_name": "insert", "kwargs": {"text": ""}}
```
  
Output:  
```json
{"func_name": "insert", "result": "ok"}
```
  
#### 带有削减的插入
  
插入一个文本到最大id，但是如果数据库达到了最大容量，它将删除最小id的数据直到数据库容量小于最大容量。最大容量可以在"ltm_server.py"的**第13行**或者**第170行**设置。  
  
Input:
```json
{"func_name": "insert_with_reduce", "kwargs": {"text": ""}}
```

Output:  
```json
{"func_name": "insert_with_reduce", "result": "ok"}
```

#### 无重复的带削减的插入  

查找文本是否已经在数据库中。如果已经在了，它什么都不做。否则，它将插入文本到最大id，但是如果数据库达到了最大容量，它将删除最小id的数据直到数据库容量小于最大容量。最大容量可以在"ltm_server.py"的**第13行**或者**第170行**设置。  

Input
```json
{"func_name": "insert_with_reduce_without_repeat", "kwargs": {"text": ""}}
```

Output
```json
{"func_name": "insert_with_reduce_without_repeat", "result": "ok"}
```

#### 查找

对目标文本进行线性搜索，返回k个相似度大于阈值的最相似的数据。如果没有足够的，就输出它所有的数据。没做HNSW真是抱歉~  
  
Input   
```json
{"func_name": "search", "kwargs": {"text": "", "k": int, "threshold": 0.0}}
```
  
Output  
```json
{"func_name": "search", "result": [{"content": "", "similarity": float, "id": int}]}
```

#### 获取当前数据的总数

获取当前数据的总数。  
  
Input  
```json
{"func_name": "get_size"}
```
  
Output  
```json
{"func_name": "get_size", "result": int}
```
  
#### 通过ID获取文本
  
获取对应id的文本。如果不存在，返回空字符串。  
  
Input  
```json
{"func_name": "get_text_by_id", "kwargs": {"id": int}}
```
 
Output  
```json
{"func_name": "get_text_by_id", "result": "text"}
```

#### 获取文本对应的ID

获取对应文本的id。如果不存在，返回-1。 
  
Input  
```json
{"func_name": "get_id_by_text", "kwargs": {"text": ""}}
```

Output
```json
{"func_name": "get_id_by_text", "result": id}
```

#### 删除

删除对应ID的数据。如果没有这样的数据，它什么都不做。  
  
Input  
```json
{"func_name": "delete", "kwargs": {"id": int}}
```
  
Output  
```json
{"func_name": "delete", "result": "ok"}
```
  
#### 更新

将对应ID的文本和向量更改为新的文本和向量。只需提供文本。  
  
Input  
```json
{"func_name": "update", "kwargs": {"id": int, "text": ""}}
```
  
Output  
```json
{"func_name": "update", "result": "ok"}
```

#### 削减

删除ID最小的n个数据。如果没有足够的数据，就全部删除。如果n不是正数，就什么都不做。

Input  
```json
{"func_name": "reduce", "kwargs": {"n": int}}
```

Output  
```json
{"func_name": "reduce", "result": "ok"}
```

#### 维护

让服务端保持运行。如果服务端10秒内没有收到这个信号，它将自动停止。请确保用一个额外的线程中每5秒发送一次这个信号。  

Input  
```json
{"func_name": "maintain"} 
```
  
Output  
```json
{"func_name": "maintain", "result": "ok"}
```

#### 退出

使服务端安全退出。

Input  
```json
{"func_name": "stop"}  
```

Output  
```json
{"signal": "exit"}
```
  
#### 异常信息

如果有异常，服务端将发送一个异常信息而不是输出，以确保每个输入都有且仅有一个输出。  
  
格式：
```json
{"status": "error", "info": str}
```