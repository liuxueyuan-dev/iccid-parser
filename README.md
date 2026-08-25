<div align="center">

# ICCID 卡片信息解析工具

**一个解析中国移动物联网卡 ICCID 编码的轻量级 Python 工具**

[![Python](https://img.shields.io/badge/Python-3.6%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)]()

</div>

## 项目简介

在物联网（IoT）设备的批量部署与运维过程中，工程师经常需要根据 SIM 卡的 **ICCID** 快速确认卡片的归属地、制卡商、生产批次等信息。ICCID 是一串 20 位的数字编码，肉眼难以直接读懂，手动对照编码表既低效又容易出错。

<img width="435" height="401" alt="image" src="https://github.com/user-attachments/assets/a0c4f57d-63d8-4e25-8ab9-8f25e218fab7" />


本项目提供一套简洁的 ICCID 解析逻辑，输入 20 位 ICCID，即可自动解析出：

| 字段 | 说明 |
| --- | --- |
| 国家 | 国家/地区代码（中国） |
| 运营商 | 所属运营商（移动/联通/电信及其物联网子网） |
| 业务接入号 | 业务接入代码 |
| 省份 | 卡的归属省份（含直辖市、港澳台、国际） |
| 生产年份 | SIM 卡生产年份（2000–2099） |
| 制卡商 | 制卡厂商（雅斯拓、武汉天喻、恒宝等） |
| 序列号 | 卡片流水序列号 |

> 当前已上线「微信小程序」，面向中国移动物联网卡（OneLink / 物联卡）场景。

## 功能特性

- ✅ 一次性解析 7 项卡片核心信息
- ✅ 覆盖 30+ 省市行政区及港澳台、国际代码
- ✅ 支持 2000–2099 年生产年份识别
- ✅ 内置 14 家主流制卡商映射
- ✅ 严格的输入校验（20 位数字格式）
- ✅ 零第三方依赖，仅使用 Python 标准库
- ✅ 纯函数式设计，易于集成到小程序 / Web / 后端服务

## ICCID 编码规则

ICCID（Integrated Circuit Card Identifier）由 ITU-T E.118 定义，中国移动物联网卡采用 20 位编码，结构如下：

```
位置(0-based)   位数    含义           示例(89860874152680201750)
[0:2]          2       行业标识       89（电信行业）
[2:4]          2       国家代码       86（中国）
[4:6]          2       运营商代码     08（中国移动物联网）
[6:8]          2       业务接入号     74
[8:10]         2       省份代码       15（山东）
[10:12]        2       生产年份       26（2026 年）
[12]           1       制卡商编号     8（恒宝）
[13:]          7       序列号         0201750
```

## 快速开始

### 环境要求

- Python 3.6+

### 运行

```bash
# 克隆仓库
git clone https://github.com/<你的用户名>/iccid-parser.git
cd iccid-parser

# 运行
python iccid_parser.py
```

按提示输入 20 位 ICCID，例如 `89860874152680201750`，输出：

```
国家：中国
运营商：中国移动物联网
运营商代码：08
业务接入号：74
省份：山东
省份代码：15
生产年份：2026
制卡商：恒宝
序列号：0201750
```

### 作为模块调用

```python
from iccid_parser import parse_iccid

info = parse_iccid("89860874152680201750")
print(info["省份"])    # 山东
print(info["制卡商"])  # 恒宝
```

## 项目结构

```
iccid-parser/
├── iccid_parser.py   # 核心解析逻辑
├── LICENSE           # MIT 许可证
├── .gitignore        # Git 忽略规则
└── README.md         # 项目说明
```

## 应用场景

- **物联网设备批量入库**：设备激活时自动解析 ICCID，写入资产台账
- **卡归属校验**：区分移动/联通/电信物联网卡，避免混卡
- **小程序 / Web 工具**：为一线运维提供即查即用的 ICCID 查询能力


## 许可证

本项目基于 [MIT License](LICENSE) 开源。

## 作者

- GitHub: https://github.com/liuxueyuan-dev
