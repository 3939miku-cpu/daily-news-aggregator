# 每日新闻聚合器 - Daily News Aggregator

📰 抓取当日热门新闻，分国内/国外两个板块，支持命令行、HTML 报告、Web 服务器三种模式。

## ✨ 功能特性

- 🇨🇳 **国内新闻**：知乎热榜、微博热搜、百度热搜、36 氪
- 🌍 **国外新闻**：Hacker News、Reddit、Product Hunt
- 📄 **多种输出**：命令行显示、HTML 报告、JSON 导出
- 🌐 **Web 服务器**：一键启动本地 Web 服务
- 🔄 **自动去重**：按标题去重，按热度排序

## 🚀 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行

```bash
python main.py
```

### 选项

```
1. 快速抓取（命令行显示）
2. 生成网页报告
3. 启动 Web 服务器
4. 测试所有新闻源
5. 退出
```

## 📁 目录结构

```
daily-news-aggregator/
├── main.py              # 主程序
├── news_fetcher.py      # 新闻抓取模块
├── renderer.py          # HTML 渲染
├── requirements.txt     # Python 依赖
├── output/              # JSON 导出目录
├── reports/             # HTML 报告目录
└── README.md            # 说明文档
```

## 🔧 配置

编辑 `news_fetcher.py` 可以：
- 添加/删除新闻源
- 修改抓取数量
- 调整超时时间

## 📊 输出示例

### 命令行输出
```
🇨🇳 国内热门新闻 TOP 10
============================================================
1. 某热门新闻标题...
   来源：知乎热榜 | 🔥 1234 热度
   链接：https://...
```

### JSON 输出
保存在 `output/news_YYYYMMDD_HHMMSS.json`

### HTML 报告
保存在 `reports/news_YYYYMMDD_HHMMSS.html`

## ⚠️ 注意事项

1. **网络要求**：需要能访问知乎、微博、Hacker News 等
2. **反爬限制**：部分网站有反爬，可能偶尔失败
3. **API 变更**：新闻源 API 可能变更，需要更新代码

## 🛠️ 开发

### 添加新闻源

在 `news_fetcher.py` 中添加新的 `fetch_xxx()` 方法：

```python
def fetch_xxx(self) -> List[Dict]:
    url = "https://api.example.com/news"
    response = self.session.get(url, timeout=15)
    data = response.json()
    
    news_list = []
    for item in data:
        news_list.append({
            "title": item["title"],
            "url": item["url"],
            "source": "XXX",
            "hot": item["hot"],
            "hot_score": item["score"],
            "timestamp": datetime.now().isoformat(),
        })
    return news_list
```

然后在 `fetch_domestic()` 或 `fetch_international()` 中调用。

### 测试

```bash
python news_fetcher.py
```

## 📝 更新日志

### v0.2.0 (2026-03-09)
- ✅ 优化错误处理和重试机制
- ✅ 增加 36 氪、Product Hunt 新闻源
- ✅ 增加 JSON 导出功能
- ✅ 改进 Reddit 抓取（多 subreddit 备用）
- ✅ 优化 User-Agent 和请求头

### v0.1.0 (2026-03-08)
- ✅ 初始版本
- ✅ 基础新闻抓取功能
- ✅ HTML 报告生成

## 📄 许可证

MIT License

## 👤 作者

**3939miku-cpu**

🔗 GitHub: https://github.com/3939miku-cpu/daily-news-aggregator
