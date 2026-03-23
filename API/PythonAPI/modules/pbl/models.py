# Flask PBL 模块数据模型
from typing import Optional, List, Dict, Any
from datetime import datetime

class PBLRequest:
    """PBL生成请求数据模型（适配 Flask 表单/JSON）"""
    def __init__(
        self,
        year: Optional[str] = None,
        grade_subject: str = "",
        textbook_version: str = "",
        unit: str = "",
        requirements: Optional[str] = None,
        content: Optional[str] = None
    ):
        self.year = year
        self.grade_subject = grade_subject
        self.textbook_version = textbook_version
        self.unit = unit
        self.requirements = requirements
        self.content = content

class PBLResponse:
    """PBL生成响应数据模型"""
    def __init__(
        self,
        success: bool,
        message: str,
        pbl_content: Optional[str] = None,
        preview_content: Optional[str] = None,
        record_id: Optional[int] = None
    ):
        self.success = success
        self.message = message
        self.pbl_content = pbl_content
        self.preview_content = preview_content
        self.record_id = record_id

class HistoryRecord:
    """历史记录数据模型"""
    def __init__(
        self,
        id: int,
        grade_subject: str,
        textbook_version: str,
        unit: str,
        generated_content: str,
        created_at: str,
        year: Optional[str] = None,
        requirements: Optional[str] = None,
        content: Optional[str] = None,
        difficulty: Optional[str] = "综合型",
        teachingHours: Optional[str] = "8"
    ):
        self.id = id
        self.year = year
        self.grade_subject = grade_subject
        self.textbook_version = textbook_version
        self.unit = unit
        self.requirements = requirements
        self.content = content
        self.generated_content = generated_content
        self.created_at = created_at
        self.difficulty = difficulty
        self.teachingHours = teachingHours

class HistoryListResponse:
    """历史记录列表响应"""
    def __init__(
        self,
        success: bool,
        records: List[Dict[str, Any]] = None,
        total: int = 0
    ):
        self.success = success
        self.records = records if records is not None else []
        self.total = total