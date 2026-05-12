#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """启动管理后台业务。"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pyshop.settings')
    
    # 拦截运行指令，输出定制化业务提示
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        print("Zachary 的本地服务已启动，一切正常...")
        
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "无法载入 Django 环境，请检查依赖安装。"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
