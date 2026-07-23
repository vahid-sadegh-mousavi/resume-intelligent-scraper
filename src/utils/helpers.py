"""
توابع کمکی برای پیکربندی و لاگ‌گیری
"""

import json
import logging
from typing import Dict


def load_config(config_path: str = "config.json") -> Dict:
    """
    بارگذاری فایل پیکربندی
    
    Returns:
        دیکشنری تنظیمات
    """
    default_config = {
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "download_dir": "downloads",
        "report_dir": "reports",
        "delay_between_requests": 3
    }
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
            default_config.update(config)
    except FileNotFoundError:
        pass
        
    return default_config


def setup_logger(name: str = "resume_scraper") -> logging.Logger:
    """
    راه‌اندازی سیستم لاگ‌گیری
    
    Returns:
        آبجکت Logger
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '[%(asctime)s] %(levelname)s: %(message)s',
            datefmt='%H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    
    return logger