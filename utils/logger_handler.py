# utils/logger_handler.py
import logging
import os
from datetime import datetime
from utils.path_tool import get_abs_path

# 日志保存根目录
LOG_ROOT = get_abs_path("logs")
os.makedirs(LOG_ROOT, exist_ok=True)

# 日志格式
DEFAULT_LOG_FORMAT = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
)

def get_logger(
    name: str = "agent",
    console_level: int = logging.INFO,
    file_level: int = logging.DEBUG,
    log_file: str = None,
) -> logging.Logger:
    """
    获取日志器
    
    参数：
    - name: 日志器名称
    - console_level: 控制台输出级别
    - file_level: 文件输出级别
    - log_file: 日志文件路径（默认按日期生成）
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)  # 日志器本身接收所有级别
    
    # 避免重复添加 Handler
    if logger.handlers:
        return logger
    
    # 控制台 Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(console_handler)
    
    # 文件 Handler
    if not log_file:
        log_file = os.path.join(
            LOG_ROOT, 
            f"{name}_{datetime.now().strftime('%Y%m%d')}.log"
        )
    
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(file_handler)
    
    return logger


# 快捷获取日志器
logger = get_logger()


if __name__ == "__main__":
    logger.info("信息日志")
    logger.error("错误日志")
    logger.warning("警告日志")
    logger.debug("调试日志")