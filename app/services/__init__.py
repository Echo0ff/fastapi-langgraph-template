# 初始化services模块，并导出所有服务。

from app.services.database import database_service

__all__ = ["database_service"]
