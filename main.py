#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日新闻聚合器 - 主程序 v0.2.0
优化版：增加错误处理、重试机制、更多新闻源
"""

import sys
import json
from pathlib import Path
from datetime import datetime

from news_fetcher import NewsFetcher, test_all_sources
from renderer import NewsRenderer


def main():
    print("\n" + "=" * 60)
    print("📰 每日新闻聚合器")
    print("=" * 60)
    print(f"\n版本：v0.2.0 (优化版)")
    print(f"日期：{datetime.now().strftime('%Y年%m月%d日 %H:%M')}")
    print()

    # 选择模式
    print("请选择模式:")
    print("  1. 快速抓取（命令行显示）")
    print("  2. 生成网页报告")
    print("  3. 启动 Web 服务器")
    print("  4. 测试所有新闻源")
    print("  5. 退出")
    print()

    choice = input("输入选项 (1/2/3/4/5): ").strip()

    if choice == "1":
        fetch_news_cli()
    elif choice == "2":
        generate_html_report()
    elif choice == "3":
        start_web_server()
    elif choice == "4":
        test_all_sources()
    elif choice == "5":
        print("\n👋 再见!")
    else:
        print("\n❌ 无效选项")


def fetch_news_cli():
    """命令行模式抓取新闻"""
    print("\n📰 正在抓取新闻...\n")

    fetcher = NewsFetcher()

    # 抓取国内新闻
    print("🇨🇳 抓取国内新闻...")
    domestic_news = fetcher.fetch_domestic()
    print(f"   ✅ 共 {len(domestic_news)} 条")

    # 抓取国外新闻
    print("🌍 抓取国外新闻...")
    international_news = fetcher.fetch_international()
    print(f"   ✅ 共 {len(international_news)} 条")

    # 显示新闻
    print("\n" + "=" * 60)
    print("🇨🇳 国内热门新闻 TOP 10")
    print("=" * 60)
    for i, news in enumerate(domestic_news[:10], 1):
        print(f"\n{i}. {news.get('title', '无标题')[:60]}")
        print(f"   来源：{news.get('source', '未知')} | {news.get('hot', 'N/A')}")
        print(f"   链接：{news.get('url', '#')}")

    print("\n" + "=" * 60)
    print("🌍 国外热门新闻 TOP 10")
    print("=" * 60)
    for i, news in enumerate(international_news[:10], 1):
        print(f"\n{i}. {news.get('title', '无标题')[:60]}")
        print(f"   来源：{news.get('source', 'Unknown')} | {news.get('hot', 'N/A')}")
        print(f"   链接：{news.get('url', '#')}")

    print("\n" + "=" * 60)
    print("✅ 新闻抓取完成！")
    
    # 保存为 JSON
    save_to_json(domestic_news, international_news)


def save_to_json(domestic, international):
    """保存新闻到 JSON 文件"""
    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = output_dir / f"news_{timestamp}.json"
    
    data = {
        "timestamp": datetime.now().isoformat(),
        "domestic": domestic,
        "international": international,
        "total": len(domestic) + len(international)
    }
    
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"💾 已保存到：{output_file}")


def generate_html_report():
    """生成 HTML 报告"""
    print("\n📰 正在生成 HTML 报告...\n")

    fetcher = NewsFetcher()
    renderer = NewsRenderer()

    # 抓取新闻
    print("🇨🇳 抓取国内新闻...")
    domestic_news = fetcher.fetch_domestic()
    print(f"   ✅ {len(domestic_news)} 条")

    print("🌍 抓取国外新闻...")
    international_news = fetcher.fetch_international()
    print(f"   ✅ {len(international_news)} 条")

    # 生成 HTML
    html = renderer.render(domestic_news, international_news)

    # 保存
    reports_dir = Path(__file__).parent / "reports"
    reports_dir.mkdir(exist_ok=True)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = reports_dir / f"news_{ts}.html"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\n✅ 报告已生成：{report_path}")

    # 尝试打开浏览器
    try:
        import webbrowser
        webbrowser.open(str(report_path))
        print("🌐 已在浏览器中打开")
    except:
        print("ℹ️  无法自动打开浏览器，请手动打开")


def start_web_server():
    """启动 Web 服务器"""
    print("\n🌐 启动 Web 服务器...")
    print("   访问地址：http://localhost:5000")
    print("   按 Ctrl+C 停止")
    print()

    try:
        from flask import Flask
        from news_fetcher import NewsFetcher
        from renderer import NewsRenderer

        app = Flask(__name__)

        @app.route("/")
        def index():
            fetcher = NewsFetcher()
            renderer = NewsRenderer()

            domestic_news = fetcher.fetch_domestic()
            international_news = fetcher.fetch_international()

            html = renderer.render(domestic_news, international_news)
            return html

        app.run(debug=True, host="0.0.0.0", port=5000)

    except ImportError:
        print("❌ 缺少 Flask，请安装：pip install flask")
    except Exception as e:
        print(f"❌ 启动失败：{e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  用户中断")
    except Exception as e:
        print(f"\n❌ 错误：{e}")
        import traceback
        traceback.print_exc()
