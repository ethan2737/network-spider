# Python 爬虫实战项目

> 本项目是一个 Python 爬虫学习实践仓库，包含多种类型的爬虫案例，从基础网站数据采集到逆向工程破解，适合爬虫初学者和进阶学习者参考。

## 项目结构

```
Spider/
├── 01_网站/                    # 网站爬虫案例
│   ├── 01_非逆向网站/          # 简单网站（requests/aiohttp）
│   └── 02_逆向网站/            # 逆向网站（JS 加密破解）
├── 02_App/                     # App 数据采集案例
├── 03_supplement_env/          # 逆向工程辅助环境（Node.js）
├── 04_Scrapy框架/              # Scrapy 框架学习
├── 05_免费IP代理池/             # 自建代理池服务
└── 06_代码模板/                 # 常用代码片段模板
```

## 快速开始

### 环境要求

- Python >= 3.10
- 依赖管理：[uv](https://github.com/astral-sh/uv)
- 可选：Node.js（用于逆向工程环境）

### 安装依赖

```bash
# 使用 uv 安装依赖
uv sync
```

### 运行示例

```bash
# 运行简单爬虫示例
python "01_网站/01_非逆向网站/01_极简壁纸.py"

# 运行代理池
python "05_免费IP代理池/step05_程序统一启动run.py"
```

## 目录详解

### 01_网站/ - 网站爬虫实战

#### 01_非逆向网站/（适合初学者）

基础爬虫案例，使用 `requests` 或 `aiohttp` 实现，涵盖多种数据类型：

| 文件 | 目标网站 | 技术点 |
|------|---------|--------|
| 01_极简壁纸.py | zzmh.cn | aiohttp 异步下载图片 |
| 05_豆瓣Top250排行榜.py | movie.douban.com | 分页爬取、HTML解析 |
| 08_当当网图书信息.py | dangdang.com | 图书数据采集 |
| 14_协程_明朝那些事儿.py | 小说网站 | asyncio 协程并发 |
| 17_广东省公共资源交易平台.py | 政府网站 | 复杂表格数据提取 |

**学习建议**：
- 先看 `01-05` 号案例，掌握基础请求和解析
- 再看 `14-15` 号案例，学习 asyncio 协程并发

#### 02_逆向网站/（进阶）

逆向工程案例，破解各种加密防护：

| 目录 | 目标网站 | 逆向技术 |
|------|---------|---------|
| 1_网易云音乐 | music.163.com | 参数加密破解 |
| 10_网易有道翻译 | fanyi.youdao.com | 签名算法 |
| 15_企查查 | qcc.com | 复杂加密分析 |
| 22_国家医保服务平台 | 政府平台 | 登录加密 |

**目录结构**：每个案例通常包含 3 个文件：
```
XX_网站名称/
├── 1-分析网站.js          # 加密逻辑分析
├── 2-提取加密.js          # 关键代码提取
└── 3-请求数据.py          # Python 实现
```

**学习建议**：
1. 先看 Python 文件了解整体流程
2. 再分析 JS 文件理解加密逻辑
3. 需要配合 `03_supplement_env/` 的 Node.js 环境

### 02_App/ - App 数据采集

App 爬虫案例，目前包含：
- 新快报 App 数据采集

### 03_supplement_env/ - 逆向环境

逆向工程辅助环境：
- **1_my_env/**：本地环境配置
- **2_target/**：目标网站 JS 文件
- **Node.js 环境**：运行 `npm install` 安装 `vm2`，用于在 Python 中执行 JS 代码

### 04_Scrapy框架/ - Scrapy 学习

Scrapy 框架项目案例，包含完整的 Scrapy 项目结构：
- ZDwangxiao：示例 Scrapy 项目

### 05_免费IP代理池/ - 自建代理服务

完整的代理池解决方案，使用 Redis 存储：

| 文件 | 功能 |
|------|------|
| step01_collections_ip.py | 从免费代理网站采集 IP |
| step02_proxy_ip_redis.py | 将 IP 存入 Redis |
| step03_verify_ip.py | 验证代理可用性 |
| step04_api接口.py | Flask API 服务（端口 10086） |
| step05_程序统一启动run.py | 一键启动所有组件 |

**使用方法**：

1. 确保 Redis 服务已启动
2. 运行代理池：
   ```bash
   python "05_免费IP代理池/step05_程序统一启动run.py"
   ```
3. 获取代理 IP：
   ```python
   import requests
   resp = requests.get("http://127.0.0.1:10086/get_ip")
   proxy = "http://" + resp.text + "/"
   ```

### 06_代码模板/ - 常用模板

可复用的代码片段：
- `proxy模板1.js` / `proxy模板2.js`：代理配置模板
- `学习笔记`：爬虫学习笔记整理

## 学习路线建议

### 阶段一：基础爬虫（1-2 周）

1. 阅读 `01_非逆向网站/` 中的基础案例
2. 重点学习：
   - HTTP 请求（requests / aiohttp）
   - HTML 解析（BeautifulSoup / lxml / xpath）
   - 数据存储（文件 / CSV / JSON）
3. 完成练习：模仿案例写一个自己的爬虫

### 阶段二：异步并发（1 周）

1. 学习 `14_协程_明朝那些事儿.py`
2. 理解 asyncio 和 aiohttp 的协程模式
3. 将之前的同步爬虫改造成异步版本

### 阶段三：逆向工程（2-4 周）

1. 配置 `03_supplement_env/` 的 Node.js 环境
2. 选择 `02_逆向网站/` 中的简单案例入手
3. 学习：
   - 浏览器开发者工具使用
   - 加密参数定位分析
   - Python 执行 JS 代码（execjs / PyExecJS）

### 阶段四：项目实战（持续）

1. 搭建代理池服务
2. 使用 Scrapy 框架开发大型项目
3. 尝试 App 爬虫（需要抓包工具）

## 技术栈

| 用途 | 库/工具 |
|------|--------|
| HTTP 请求 | requests, aiohttp |
| HTML 解析 | BeautifulSoup4, lxml, pyquery |
| 异步并发 | asyncio, aiohttp |
| 数据存储 | csv, json, pandas |
| JS 执行 | PyExecJS, vm2 (Node.js) |
| 代理池 | Flask, redis-py |
| 爬虫框架 | Scrapy |
| 依赖管理 | uv |

## 注意事项

1. **合法合规**：本项目仅供学习研究，请遵守目标网站的 robots.txt 和相关法律法规
2. **频率控制**：爬取时设置合理的延迟，避免对目标服务器造成压力
3. **尊重版权**：下载的内容请勿用于商业用途
4. **路径修改**：部分案例使用 Windows 绝对路径（如 `D:\桌面壁纸`），运行前请修改为本地路径

## 贡献与反馈

欢迎提交 Issue 或 PR：
- 发现代码问题
- 分享新的爬虫案例
- 改进文档说明

## 许可证

本项目仅供学习交流使用，请勿用于非法用途。
