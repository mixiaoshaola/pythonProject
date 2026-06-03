from langchain_core.documents import Document
from core.vector_store import VectorStoreManager
import os
from pathlib import Path


class KnowledgeService:

    def __init__(self):
        self.store = VectorStoreManager.get_knowledge_vector_store()

    def save(self, text, metadata):
        """保存单个文档"""
        doc = Document(
            page_content=text,
            metadata=metadata
        )
        self.store.add_documents([doc])

    def save_from_txt(self, txt_path, metadata):
        """从txt文件加载并保存"""
        with open(txt_path, 'r', encoding='utf-8') as f:
            content = f.read()

        self.save(content, metadata)
        print(f"✓ 已加载: {metadata.get('title')} - {txt_path}")

    def batch_load_from_directory(self, docs_dir='knowledge_docs'):
        """批量加载目录下的所有txt文件"""
        docs_path = Path(docs_dir)

        # 定义文件对应的元数据
        file_config = {
            'transport_regulations.txt': {
                'title': '运输管理规范 V2.1',
                'category': 'RULE',
                'source': '公司运输管理部',
                'version': '2.1'
            },
            'warehouse_sop.txt': {
                'title': '仓储标准作业程序 V3.0',
                'category': 'SOP',
                'source': '仓储运营部',
                'version': '3.0'
            },
            'safety_regulations.txt': {
                'title': '仓库安全管理条例',
                'category': 'SAFETY',
                'source': '安全环保部',
                'version': '1.0'
            },
            'inventory_management.txt': {
                'title': '库存管理制度',
                'category': 'RULE',
                'source': '供应链管理部',
                'version': '1.0'
            }
        }

        for filename, metadata in file_config.items():
            file_path = docs_path / filename
            if file_path.exists():
                self.save_from_txt(
                    txt_path=file_path,
                    metadata=metadata
                )
            else:
                print(f"⚠️ 文件不存在: {file_path}")

        print(f"\n✅ 批量加载完成，共加载 {len(file_config)} 个文档")

    def similarity_search(self, query: str, k: int = 5, category: str = None):
        """知识库检索（RAG）"""
        filter_dict = {}
        if category:
            filter_dict["category"] = category
        return self.store.similarity_search(
            query=query,
            k=k,
            filter=filter_dict
        )