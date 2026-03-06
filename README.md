# VDBLite

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

 - [简体中文](./README.zh-CN.md)

## Introduction

This is just a light-weighted vector database, made by SQLite-vec.  
  
It uses "paraphrase-multilingual-MiniLM-L12-v2" in ONNX format, int8, for embedding.  
This model was originally trained by sentence-transformers, please Refer to the original source:  
https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2  
It is under Apache-2.0 Lisence.  

This stuff uses Sqlite-vec for managing vectors. See the original repo:  
https://github.com/asg017/sqlite-vec  
It is under MIT, Apache-2.0 Lisence.  

## Install & Build  

### Step 1: Requirements

```cmd
pip install -r requirements.txt
```

Try not to use python version lower than 3.8 or higher than 3.13.

### Step 2: Build

```cmd
nuitka --onefile --include-data-files=vec0.dll=vec0.dll --nofollow-import-to=tensorflow --nofollow-import-to=torch --nofollow-import-to=torchvision --nofollow-import-to=torchaudio --nofollow-import-to=onnxruntime-extensions --nofollow-import-to=onnxruntime.tools --nofollow-import-to=onnxruntime.training --nofollow-import-to=onnx --nofollow-import-to=tensorboard --nofollow-import-to=tensorboardX --nofollow-import-to=jax --nofollow-import-to=paddlepaddle --nofollow-import-to=mxnet --nofollow-import-to=sklearn --nofollow-import-to=scipy --nofollow-import-to=matplotlib --nofollow-import-to=seaborn --nofollow-import-to=pandas --nofollow-import-to=openpyxl --nofollow-import-to=xlrd --nofollow-import-to=IPython --nofollow-import-to=notebook --nofollow-import-to=test --nofollow-import-to=unittest --nofollow-import-to=pytest --nofollow-import-to=setuptools --nofollow-import-to=pip --nofollow-import-to=wheel --nofollow-import-to=pkg_resources ltm_server.py
```

Yeah. Such a long command. This should give you the one file built version.  

## How To Use

- [See here](./HowToUse.md)