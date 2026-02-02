#!/usr/bin/env python3
"""
日志记录和监控示例

演示如何在Python应用中实现结构化日志记录、错误监控和性能监控。
"""

import logging
import json
import time
import sys
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional
import traceback


class JSONFormatter(logging.Formatter):
    """JSON格式的日志格式化器"""
    
    def format(self, record: logging.LogRecord) -> str:
        """格式化日志记录为JSON"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
            "process": record.process,
            "thread": record.thread
        }
        
        # 添加异常信息
        if record.exc_info:
            log_entry["exception"] = {
                "type": record.exc_info[0].__name__,
                "message": str(record.exc_info[1]),
                "traceback": traceback.format_exception(*record.exc_info)
            }
        
        # 添加自定义字段
        for key, value in record.__dict__.items():
            if key not in log_entry and not key.startswith('_'):
                if key not in ['name', 'msg', 'args', 'levelname', 'levelno', 
                              'pathname', 'filename', 'module', 'lineno', 
                              'funcName', 'created', 'msecs', 'relativeCreated',
                              'thread', 'threadName', 'processName', 'process',
                              'getMessage', 'exc_info', 'exc_text', 'stack_info']:
                    log_entry[key] = value
        
        return json.dumps(log_entry, ensure_ascii=False)


class StructuredLogger:
    """结构化日志记录器"""
    
    def __init__(self, name: str, log_level: str = "INFO", log_file: Optional[str] = None):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, log_level.upper()))
        
        # 清除现有处理器
        self.logger.handlers.clear()
        
        # 控制台处理器
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(JSONFormatter())
        self.logger.addHandler(console_handler)
        
        # 文件处理器
        if log_file:
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            
            file_handler = logging.FileHandler(log_file, encoding='utf-8')
            file_handler.setFormatter(JSONFormatter())
            self.logger.addHandler(file_handler)
    
    def info(self, message: str, **kwargs):
        """记录信息日志"""
        self.logger.info(message, extra=kwargs)
    
    def warning(self, message: str, **kwargs):
        """记录警告日志"""
        self.logger.warning(message, extra=kwargs)
    
    def error(self, message: str, **kwargs):
        """记录错误日志"""
        self.logger.error(message, extra=kwargs)
    
    def debug(self, message: str, **kwargs):
        """记录调试日志"""
        self.logger.debug(message, extra=kwargs)
    
    def critical(self, message: str, **kwargs):
        """记录严重错误日志"""
        self.logger.critical(message, extra=kwargs)


class RequestLogger:
    """HTTP请求日志记录器"""
    
    def __init__(self, logger: StructuredLogger):
        self.logger = logger
    
    def log_request(self, method: str, url: str, status_code: int, 
                   duration: float, user_id: Optional[str] = None,
                   request_id: Optional[str] = None):
        """记录HTTP请求"""
        self.logger.info(
            "HTTP request completed",
            method=method,
            url=url,
            status_code=status_code,
            duration_ms=round(duration * 1000, 2),
            user_id=user_id,
            request_id=request_id
        )


class ErrorMonitor:
    """错误监控器"""
    
    def __init__(self, logger: StructuredLogger):
        self.logger = logger
        self.error_counts = {}
    
    def log_error(self, error: Exception, context: Optional[Dict[str, Any]] = None):
        """记录错误"""
        error_type = type(error).__name__
        error_message = str(error)
        
        # 更新错误计数
        self.error_counts[error_type] = self.error_counts.get(error_type, 0) + 1
        
        self.logger.error(
            "Application error occurred",
            error_type=error_type,
            error_message=error_message,
            error_count=self.error_counts[error_type],
            context=context or {},
            exc_info=True
        )
    
    def get_error_stats(self) -> Dict[str, int]:
        """获取错误统计"""
        return self.error_counts.copy()


class PerformanceMonitor:
    """性能监控器"""
    
    def __init__(self, logger: StructuredLogger):
        self.logger = logger
        self.metrics = {}
    
    def record_metric(self, name: str, value: float, unit: str = "ms"):
        """记录性能指标"""
        if name not in self.metrics:
            self.metrics[name] = []
        
        self.metrics[name].append(value)
        
        self.logger.info(
            "Performance metric recorded",
            metric_name=name,
            metric_value=value,
            metric_unit=unit
        )
    
    def get_metric_stats(self, name: str) -> Optional[Dict[str, float]]:
        """获取指标统计"""
        if name not in self.metrics:
            return None
        
        values = self.metrics[name]
        return {
            "count": len(values),
            "min": min(values),
            "max": max(values),
            "avg": sum(values) / len(values),
            "total": sum(values)
        }


class HealthChecker:
    """健康检查器"""
    
    def __init__(self, logger: StructuredLogger):
        self.logger = logger
        self.checks = {}
    
    def add_check(self, name: str, check_func):
        """添加健康检查"""
        self.checks[name] = check_func
    
    def run_checks(self) -> Dict[str, Any]:
        """运行所有健康检查"""
        results = {
            "status": "healthy",
            "timestamp": datetime.utcnow().isoformat(),
            "checks": {}
        }
        
        for name, check_func in self.checks.items():
            try:
                start_time = time.time()
                check_result = check_func()
                duration = time.time() - start_time
                
                results["checks"][name] = {
                    "status": "healthy" if check_result else "unhealthy",
                    "duration_ms": round(duration * 1000, 2)
                }
                
                if not check_result:
                    results["status"] = "unhealthy"
                
            except Exception as e:
                results["checks"][name] = {
                    "status": "error",
                    "error": str(e)
                }
                results["status"] = "unhealthy"
                
                self.logger.error(
                    "Health check failed",
                    check_name=name,
                    error=str(e)
                )
        
        self.logger.info(
            "Health check completed",
            overall_status=results["status"],
            checks_count=len(self.checks)
        )
        
        return results


def demonstrate_structured_logging():
    """演示结构化日志记录"""
    print("=== 结构化日志记录演示 ===")
    
    # 创建结构化日志记录器
    logger = StructuredLogger("demo_app", "INFO", "logs/app.log")
    
    # 记录不同类型的日志
    logger.info("应用启动", version="1.0.0", environment="development")
    logger.warning("配置警告", config_key="SECRET_KEY", issue="使用默认值")
    logger.debug("调试信息", user_id="12345", action="login_attempt")
    
    # 记录带有自定义字段的日志
    logger.info(
        "用户操作",
        user_id="12345",
        action="create_post",
        post_id="67890",
        ip_address="192.168.1.1"
    )
    
    print("✅ 结构化日志已记录到控制台和文件")


def demonstrate_request_logging():
    """演示请求日志记录"""
    print("\n=== 请求日志记录演示 ===")
    
    logger = StructuredLogger("request_logger")
    request_logger = RequestLogger(logger)
    
    # 模拟HTTP请求
    requests = [
        ("GET", "/api/users", 200, 0.045, "user123", "req-001"),
        ("POST", "/api/posts", 201, 0.123, "user456", "req-002"),
        ("GET", "/api/posts/123", 404, 0.012, None, "req-003"),
        ("PUT", "/api/users/456", 500, 1.234, "user789", "req-004")
    ]
    
    for method, url, status, duration, user_id, req_id in requests:
        request_logger.log_request(method, url, status, duration, user_id, req_id)
    
    print("✅ 请求日志记录完成")


def demonstrate_error_monitoring():
    """演示错误监控"""
    print("\n=== 错误监控演示 ===")
    
    logger = StructuredLogger("error_monitor")
    error_monitor = ErrorMonitor(logger)
    
    # 模拟不同类型的错误
    errors = [
        ValueError("无效的用户ID"),
        ConnectionError("数据库连接失败"),
        KeyError("缺少必需的配置项"),
        ValueError("无效的邮箱格式"),
        TimeoutError("请求超时")
    ]
    
    for error in errors:
        context = {
            "user_id": "12345",
            "endpoint": "/api/test",
            "timestamp": datetime.utcnow().isoformat()
        }
        error_monitor.log_error(error, context)
    
    # 显示错误统计
    stats = error_monitor.get_error_stats()
    print(f"错误统计: {stats}")


def demonstrate_performance_monitoring():
    """演示性能监控"""
    print("\n=== 性能监控演示 ===")
    
    logger = StructuredLogger("performance_monitor")
    perf_monitor = PerformanceMonitor(logger)
    
    # 模拟性能指标
    import random
    
    # 数据库查询时间
    for _ in range(10):
        query_time = random.uniform(10, 100)
        perf_monitor.record_metric("db_query_time", query_time, "ms")
    
    # API响应时间
    for _ in range(15):
        response_time = random.uniform(50, 500)
        perf_monitor.record_metric("api_response_time", response_time, "ms")
    
    # 显示统计信息
    db_stats = perf_monitor.get_metric_stats("db_query_time")
    api_stats = perf_monitor.get_metric_stats("api_response_time")
    
    print(f"数据库查询统计: {db_stats}")
    print(f"API响应统计: {api_stats}")


def demonstrate_health_checks():
    """演示健康检查"""
    print("\n=== 健康检查演示 ===")
    
    logger = StructuredLogger("health_checker")
    health_checker = HealthChecker(logger)
    
    # 添加健康检查
    def database_check():
        """模拟数据库健康检查"""
        import random
        return random.choice([True, True, True, False])  # 75%成功率
    
    def redis_check():
        """模拟Redis健康检查"""
        return True
    
    def external_api_check():
        """模拟外部API健康检查"""
        import random
        return random.choice([True, False])  # 50%成功率
    
    health_checker.add_check("database", database_check)
    health_checker.add_check("redis", redis_check)
    health_checker.add_check("external_api", external_api_check)
    
    # 运行健康检查
    results = health_checker.run_checks()
    print(f"健康检查结果: {json.dumps(results, indent=2, ensure_ascii=False)}")


def create_logging_config_example():
    """创建日志配置示例"""
    print("\n=== 创建日志配置示例 ===")
    
    config_content = """# logging_config.py
import logging.config

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
        },
        'json': {
            '()': 'pythonjsonlogger.jsonlogger.JsonFormatter',
            'format': '%(asctime)s %(name)s %(levelname)s %(message)s'
        }
    },
    'handlers': {
        'console': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'standard',
            'stream': 'ext://sys.stdout'
        },
        'file': {
            'level': 'DEBUG',
            'class': 'logging.handlers.RotatingFileHandler',
            'formatter': 'json',
            'filename': 'logs/app.log',
            'maxBytes': 10485760,  # 10MB
            'backupCount': 5
        },
        'error_file': {
            'level': 'ERROR',
            'class': 'logging.handlers.RotatingFileHandler',
            'formatter': 'json',
            'filename': 'logs/error.log',
            'maxBytes': 10485760,  # 10MB
            'backupCount': 5
        }
    },
    'loggers': {
        '': {  # root logger
            'handlers': ['console', 'file', 'error_file'],
            'level': 'DEBUG',
            'propagate': False
        },
        'uvicorn': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False
        }
    }
}

def setup_logging():
    logging.config.dictConfig(LOGGING_CONFIG)
"""
    
    config_path = Path("example_logging_config.py")
    with open(config_path, 'w', encoding='utf-8') as f:
        f.write(config_content)
    
    print(f"✅ 创建文件: {config_path}")


def main():
    """主函数"""
    print("日志记录和监控示例")
    print("=" * 40)
    
    # 创建日志目录
    Path("logs").mkdir(exist_ok=True)
    
    # 演示各种功能
    demonstrate_structured_logging()
    demonstrate_request_logging()
    demonstrate_error_monitoring()
    demonstrate_performance_monitoring()
    demonstrate_health_checks()
    
    # 创建配置示例
    create_logging_config_example()
    
    print("\n日志记录和监控最佳实践:")
    print("1. 使用结构化日志格式（JSON）")
    print("2. 记录关键业务事件和错误")
    print("3. 实现日志轮转避免磁盘空间问题")
    print("4. 监控应用性能指标")
    print("5. 实现健康检查端点")
    print("6. 设置错误告警机制")
    print("7. 保护敏感信息不被记录")
    print("8. 使用统一的日志格式和字段")


if __name__ == "__main__":
    main()