"""
🤖 رزومه‌یاب هوشمند - Intelligent Resume Scraper
نسخه‌ی عمومی برای نمایش در گیت‌هاب
"""

import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt

# فقط کلاس‌های اصلی رو ایمپورت کن
from .core.agent import IntelligentAgent
from .core.ranker import ResumeRanker
from .utils.helpers import load_config, setup_logger


class ResumeScraperApp:
    """
    برنامه‌ی اصلی رزومه‌یاب هوشمند
    
    این برنامه با استفاده از الگوریتم‌های NLP و Transformer
    فرآیند جذب و استخدام را خودکار می‌کند.
    """
    
    def __init__(self):
        self.config = load_config()
        self.logger = setup_logger()
        self.agent = IntelligentAgent(self.config)
        self.ranker = ResumeRanker()
        
    def run(self):
        """اجرای اصلی برنامه"""
        self.logger.info("🚀 شروع رزومه‌یاب هوشمند")
        # رابط کاربری در نسخه‌ی کامل پیاده‌سازی شده است
        pass


def main():
    """نقطه‌ی ورود برنامه"""
    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.RightToLeft)
    
    scraper = ResumeScraperApp()
    scraper.run()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()