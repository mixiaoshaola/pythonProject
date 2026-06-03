#!/usr/bin/env python
"""
批量加载知识文档到向量库
使用方法: python scripts/load_knowledge.py
"""
import asyncio
import selectors
import sys

# 终极修复：替换 Windows 上 asyncio 的默认事件循环策略
if sys.platform == 'win32':
    class SelectorEventLoopPolicy(asyncio.DefaultEventLoopPolicy):
        def new_event_loop(self):
            return asyncio.SelectorEventLoop(selectors.SelectSelector())

    # 这行代码会彻底替换默认策略，影响所有后续的 get_event_loop() 调用
    asyncio.set_event_loop_policy(SelectorEventLoopPolicy())

from pathlib import Path

from service.knowledge_service import KnowledgeService

# 添加项目根目录到路径
sys.path.append(str(Path(__file__).parent.parent))

import time


def main():
    print("=" * 60)
    print("开始加载知识文档到向量库")
    print("=" * 60)

    ks = KnowledgeService()

    # 批量加载所有txt文档
    ks.batch_load_from_directory(docs_dir='knowledge_docs')

    print("\n" + "=" * 60)
    print("验证加载结果")
    print("=" * 60)

    # 测试查询
    test_queries = [
        ("叉车操作规程", None),
        ("库存盘点流程", None),
        ("消防安全规定", "SAFETY"),
        ("运输车辆检查", "RULE"),
    ]

    for query, category in test_queries:
        print(f"\n🔍 查询: {query}")
        if category:
            print(f"   过滤类别: {category}")

        results = ks.similarity_search(query, k=2, category=category)

        for i, doc in enumerate(results, 1):
            title = doc.metadata.get('title', '未知')
            cat = doc.metadata.get('category', '未知')
            content_preview = doc.page_content[:80].replace('\n', ' ')
            print(f"   {i}. [{cat}] {title}")
            print(f"      {content_preview}...")

    print("\n✅ 知识库加载完成！")


if __name__ == "__main__":
    start_time = time.time()
    main()
    elapsed = time.time() - start_time
    print(f"\n⏱️ 总耗时: {elapsed:.2f}秒")