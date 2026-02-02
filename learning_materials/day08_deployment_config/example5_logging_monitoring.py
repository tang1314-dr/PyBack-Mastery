#!/usr/bin/env python3
"""
日志记录和监控示例

这个脚本演示了Python应用中的日志记录和监控，包括：
1. 结构化日志记录
2. 日志轮转和管理
3. 错误监控和告警
4. 性能监控
5. 健康检查端点

运行方式：
python example5_logging_monitoring.py
"""

import os
import sys
import json
import time
import logging
import logging.handlers
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
import traceback
import threading
import queue
import psutil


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
            "thread": record.thread,
            "thread_name": record.threadName
        }
        
        # 添加异常信息
        if record.exc_info:
            log_entry["exception"] = {
                "type": record.exc_info[0].__name__,
                "message": str(record.exc_info[1]),
                "traceback": traceback.format_exception(*record.exc_info)
            }
        
        # 添加自定义字段
        for attr in ['user_id', 'request_id', 'correlation_id', 'duration']:
            if hasattr(record, attr):
                log_entry[attr] = getattr(record, attr)
        
        return json.dumps(log_entry, ensure_ascii=False)


class StructuredLogger:
    """结构化日志记录器"""
    
    def __init__(self, name: str, log_level: str = "INFO", log_file: str = None):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, log_level.upper()))
        
        # 清除现有处理器
        self.logger.handlers.clear()
        
        # 控制台处理器
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(JSONFormatter())
        self.logger.addHandler(console_handler)
        
        # 文件处理器（如果指定）
        if log_file:
            self._setup_file_handler(log_file)
    
    def _setup_file_handler(self, log_file: str):
        """设置文件处理器"""
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 使用轮转文件处理器
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setFormatter(JSONFormatter())
        self.logger.addHandler(file_handler)
    
    def info(self, message: str, **kwargs):
        """记录信息日志"""
        self._log(logging.INFO, message, **kwargs)
    
    def warning(self, message: str, **kwargs):
        """记录警告日志"""
        self._log(logging.WARNING, message, **kwargs)
    
    def error(self, message: str, **kwargs):
        """记录错误日志"""
        self._log(logging.ERROR, message, **kwargs)
    
    def debug(self, message: str, **kwargs):
        """记录调试日志"""
        self._log(logging.DEBUG, message, **kwargs)
    
    def _log(self, level: int, message: str, **kwargs):
        """内部日志记录方法"""
        # 创建日志记录
        record = self.logger.makeRecord(
            self.logger.name, level, __file__, 0, message, (), None
        )
        
        # 添加自定义字段
        for key, value in kwargs.items():
            setattr(record, key, value)
        
        self.logger.handle(record)


class ErrorMonitor:
    """错误监控器"""
    
    def __init__(self, logger: StructuredLogger):
        self.logger = logger
        self.error_counts = {}
        self.error_threshold = 10  # 错误阈值
        self.time_window = 300  # 5分钟时间窗口
    
    def log_error(self, error: Exception, context: Dict[str, Any] = None):
        """记录错误"""
        error_type = type(error).__name__
        error_message = str(error)
        
        # 更新错误计数
        current_time = time.time()
        if error_type not in self.error_counts:
            self.error_counts[error_type] = []
        
        self.error_counts[error_type].append(current_time)
        
        # 清理过期的错误记录
        cutoff_time = current_time - self.time_window
        self.error_counts[error_type] = [
            t for t in self.error_counts[error_type] if t > cutoff_time
        ]
        
        # 检查是否需要告警
        error_count = len(self.error_counts[error_type])
        should_alert = error_count >= self.error_threshold
        
        # 记录错误日志
        self.logger.error(
            f"Application error: {error_message}",
            error_type=error_type,
            error_count=error_count,
            should_alert=should_alert,
            context=context or {},
            traceback=traceback.format_exc()
        )
        
        # 发送告警（如果需要）
        if should_alert:
            self._send_alert(error_type, error_count)
    
    def _send_alert(self, error_type: str, error_count: int):
        """发送告警"""
        alert_message = f"High error rate detected: {error_type} occurred {error_count} times in {self.time_window} seconds"
        
        self.logger.warning(
            "Alert triggered",
            alert_type="high_error_rate",
            error_type=error_type,
            error_count=error_count,
            message=alert_message
        )
        
        # 这里可以集成实际的告警系统
        # 例如：发送邮件、Slack通知、调用webhook等
        print(f"🚨 ALERT: {alert_message}")


class PerformanceMonitor:
    """性能监控器"""
    
    def __init__(self, logger: StructuredLogger):
        self.logger = logger
        self.metrics = {}
        self.start_time = time.time()
    
    def record_request(self, method: str, path: str, duration: float, status_code: int):
        """记录请求指标"""
        self.logger.info(
            "HTTP request completed",
            method=method,
            path=path,
            duration=duration,
            status_code=status_code,
            metric_type="http_request"
        )
        
        # 更新内存中的指标
        key = f"{method}:{path}"
        if key not in self.metrics:
            self.metrics[key] = {
                "count": 0,
                "total_duration": 0,
                "min_duration": float('inf'),
                "max_duration": 0,
                "status_codes": {}
            }
        
        metric = self.metrics[key]
        metric["count"] += 1
        metric["total_duration"] += duration
        metric["min_duration"] = min(metric["min_duration"], duration)
        metric["max_duration"] = max(metric["max_duration"], duration)
        
        if status_code not in metric["status_codes"]:
            metric["status_codes"][status_code] = 0
        metric["status_codes"][status_code] += 1
    
    def get_system_metrics(self) -> Dict[str, Any]:
        """获取系统指标"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            return {
                "cpu_usage_percent": cpu_percent,
                "memory_usage_percent": memory.percent,
                "memory_available_mb": memory.available // (1024 * 1024),
                "disk_usage_percent": disk.percent,
                "disk_free_gb": disk.free // (1024 * 1024 * 1024),
                "uptime_seconds": time.time() - self.start_time
            }
        except Exception as e:
            self.logger.error(f"Failed to get system metrics: {e}")
            return {}
    
    def log_system_metrics(self):
        """记录系统指标"""
        metrics = self.get_system_metrics()
        if metrics:
            self.logger.info(
                "System metrics",
                metric_type="system",
                **metrics
            )
    
    def get_application_metrics(self) -> Dict[str, Any]:
        """获取应用指标"""
        total_requests = sum(m["count"] for m in self.metrics.values())
        
        if total_requests == 0:
            return {"total_requests": 0}
        
        # 计算平均响应时间
        total_duration = sum(m["total_duration"] for m in self.metrics.values())
        avg_response_time = total_duration / total_requests
        
        # 统计状态码
        status_code_counts = {}
        for metric in self.metrics.values():
            for code, count in metric["status_codes"].items():
                if code not in status_code_counts:
                    status_code_counts[code] = 0
                status_code_counts[code] += count
        
        return {
            "total_requests": total_requests,
            "average_response_time": avg_response_time,
            "status_code_distribution": status_code_counts,
            "endpoint_metrics": {
                path: {
                    "count": metric["count"],
                    "avg_duration": metric["total_duration"] / metric["count"],
                    "min_duration": metric["min_duration"],
                    "max_duration": metric["max_duration"]
                }
                for path, metric in self.metrics.items()
            }
        }


class HealthChecker:
    """健康检查器"""
    
    def __init__(self, logger: StructuredLogger):
        self.logger = logger
        self.checks = {}
    
    def add_check(self, name: str, check_func, timeout: int = 5):
        """添加健康检查"""
        self.checks[name] = {
            "func": check_func,
            "timeout": timeout
        }
    
    def run_health_checks(self) -> Dict[str, Any]:
        """运行所有健康检查"""
        results = {
            "status": "healthy",
            "timestamp": datetime.utcnow().isoformat(),
            "checks": {}
        }
        
        for name, check_config in self.checks.items():
            try:
                start_time = time.time()
                
                # 运行检查（简化版本，实际应该使用超时）
                check_result = check_config["func"]()
                
                duration = time.time() - start_time
                
                results["checks"][name] = {
                    "status": "healthy" if check_result else "unhealthy",
                    "duration": duration,
                    "message": "OK" if check_result else "Check failed"
                }
                
                if not check_result:
                    results["status"] = "unhealthy"
                
            except Exception as e:
                results["checks"][name] = {
                    "status": "unhealthy",
                    "duration": 0,
                    "message": str(e)
                }
                results["status"] = "unhealthy"
                
                self.logger.error(
                    f"Health check failed: {name}",
                    check_name=name,
                    error=str(e)
                )
        
        # 记录健康检查结果
        self.logger.info(
            "Health check completed",
            overall_status=results["status"],
            check_count=len(self.checks),
            healthy_checks=sum(1 for c in results["checks"].values() if c["status"] == "healthy")
        )
        
        return results


def simulate_application_activity(logger: StructuredLogger, error_monitor: ErrorMonitor, perf_monitor: PerformanceMonitor):
    """模拟应用活动"""
    print("\n=== 模拟应用活动 ===")
    
    # 模拟HTTP请求
    import random
    
    endpoints = [
        ("GET", "/api/users"),
        ("POST", "/api/users"),
        ("GET", "/api/posts"),
        ("PUT", "/api/posts/1"),
        ("DELETE", "/api/posts/1")
    ]
    
    for i in range(20):
        method, path = random.choice(endpoints)
        duration = random.uniform(0.1, 2.0)
        status_code = random.choices([200, 201, 400, 404, 500], weights=[70, 10, 10, 5, 5])[0]
        
        # 记录请求
        perf_monitor.record_request(method, path, duration, status_code)
        
        # 模拟错误
        if status_code >= 500:
            try:
                if random.random() < 0.5:
                    raise ValueError("Database connection failed")
                else:
                    raise RuntimeError("Service unavailable")
            except Exception as e:
                error_monitor.log_error(e, {
                    "request_method": method,
                    "request_path": path,
                    "status_code": status_code
                })
        
        # 记录正常日志
        logger.info(
            f"Processing {method} {path}",
            request_id=f"req-{i:04d}",
            user_id=f"user-{random.randint(1, 100)}",
            duration=duration
        )
        
        time.sleep(0.1)  # 短暂延迟


def main():
    """主函数"""
    print("Python日志记录和监控示例")
    print("=" * 50)
    
    # 创建日志目录
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    # 创建结构化日志记录器
    logger = StructuredLogger(
        name="backend-app",
        log_level="INFO",
        log_file="logs/app.log"
    )
    
    # 创建监控组件
    error_monitor = ErrorMonitor(logger)
    perf_monitor = PerformanceMonitor(logger)
    health_checker = HealthChecker(logger)
    
    # 添加健康检查
    def check_database():
        # 模拟数据库检查
        return random.random() > 0.1  # 90%成功率
    
    def check_redis():
        # 模拟Redis检查
        return random.random() > 0.05  # 95%成功率
    
    health_checker.add_check("database", check_database)
    health_checker.add_check("redis", check_redis)
    
    # 记录应用启动
    logger.info(
        "Application starting",
        version="1.0.0",
        environment="development",
        pid=os.getpid()
    )
    
    # 模拟应用活动
    simulate_application_activity(logger, error_monitor, perf_monitor)
    
    # 记录系统指标
    print("\n=== 系统指标 ===")
    perf_monitor.log_system_metrics()
    
    # 显示应用指标
    print("\n=== 应用指标 ===")
    app_metrics = perf_monitor.get_application_metrics()
    print(json.dumps(app_metrics, indent=2, ensure_ascii=False))
    
    # 运行健康检查
    print("\n=== 健康检查 ===")
    health_results = health_checker.run_health_checks()
    print(json.dumps(health_results, indent=2, ensure_ascii=False))
    
    # 记录应用关闭
    logger.info(
        "Application shutting down",
        uptime_seconds=time.time() - perf_monitor.start_time
    )
    
    print("\n=== 日志记录和监控最佳实践 ===")
    best_practices = [
        "1. 使用结构化日志（JSON格式）",
        "2. 包含上下文信息（请求ID、用户ID等）",
        "3. 设置适当的日志级别",
        "4. 实现日志轮转避免磁盘空间问题",
        "5. 监控错误率和响应时间",
        "6. 实现健康检查端点",
        "7. 设置告警阈值",
        "8. 记录业务指标",
        "9. 使用分布式追踪（如Jaeger）",
        "10. 集成外部监控服务（如Prometheus、Grafana）"
    ]
    
    for practice in best_practices:
        print(f"  {practice}")
    
    print(f"\n日志文件已保存到: {log_dir.absolute()}")
    print("示例运行完成！")


if __name__ == "__main__":
    main()