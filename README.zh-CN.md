# VDBLite

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

 - [English](./README.md)

## 简介

这是一个轻量兼容性强的向量数据库，基于SQLite-vec实现。
  
它使用ONNX格式、int8量化的"paraphrase-multilingual-MiniLM-L12-v2"模型进行文本嵌入。
该模型最初由sentence-transformers训练，原始来源请参阅：
https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2  
它采用 Apache-2.0 协议。  

这个系统使用Sqlite-vec来管理向量。请参阅原始仓库：
https://github.com/asg017/sqlite-vec  
它采用 MIT, Apache-2.0 协议。  

## 安装与编译  

### 第一步：安装依赖

```cmd
pip install -r requirements.txt
```

尽量别用低于3.8或者高于3.13的python版本。  

### 第二步：编译

```cmd
nuitka --onefile --include-data-files=vec0.dll=vec0.dll --nofollow-import-to=tensorflow --nofollow-import-to=torch --nofollow-import-to=torchvision --nofollow-import-to=torchaudio --nofollow-import-to=onnxruntime-extensions --nofollow-import-to=onnxruntime.tools --nofollow-import-to=onnxruntime.training --nofollow-import-to=onnx --nofollow-import-to=tensorboard --nofollow-import-to=tensorboardX --nofollow-import-to=jax --nofollow-import-to=paddlepaddle --nofollow-import-to=mxnet --nofollow-import-to=sklearn --nofollow-import-to=scipy --nofollow-import-to=matplotlib --nofollow-import-to=seaborn --nofollow-import-to=pandas --nofollow-import-to=openpyxl --nofollow-import-to=xlrd --nofollow-import-to=IPython --nofollow-import-to=notebook --nofollow-import-to=test --nofollow-import-to=unittest --nofollow-import-to=pytest --nofollow-import-to=setuptools --nofollow-import-to=pip --nofollow-import-to=wheel --nofollow-import-to=pkg_resources ltm_server.py
```

## 文档

- [See here](./HowToUse.zh-CN.md)