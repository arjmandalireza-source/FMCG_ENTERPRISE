# code_analyzer.py
import os
import sys
import subprocess
import json
from pathlib import Path

# ============================================================
# تنظیمات
# ============================================================

PROJECT_PATH = Path(__file__).parent
FILES_TO_ANALYZE = [
    'app_simple_complete.py',
    'dbt_query_engine.py',
    'database/enterprise_repository.py',
    'database/repository.py',
    'semantic_layer.py',
    'query_planner.py',
    'analytical_engine.py',
    'predictive_engine.py',
]

# ============================================================
# ۱. بررسی نحوی (Syntax Check)
# ============================================================

def check_syntax():
    print("\n" + "=" * 60)
    print("🔍 بررسی خطاهای نحوی (Syntax Errors)")
    print("=" * 60)
    
    for file in FILES_TO_ANALYZE:
        file_path = PROJECT_PATH / file
        if not file_path.exists():
            print(f"❌ فایل {file} وجود ندارد!")
            continue
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
            compile(code, file, 'exec')
            print(f"✅ {file}: بدون خطای نحوی")
        except SyntaxError as e:
            print(f"❌ {file}: {e}")

# ============================================================
# ۲. بررسی واردات (Import Check)
# ============================================================

def check_imports():
    print("\n" + "=" * 60)
    print("🔍 بررسی واردات (Import Analysis)")
    print("=" * 60)
    
    for file in FILES_TO_ANALYZE:
        file_path = PROJECT_PATH / file
        if not file_path.exists():
            continue
        
        try:
            result = subprocess.run(
                [sys.executable, '-c', f'import {file.replace("/", ".").replace(".py", "")}'],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                print(f"✅ {file}: واردات صحیح")
            else:
                print(f"⚠️ {file}: {result.stderr.strip()[:100]}")
        except Exception as e:
            print(f"❌ {file}: {e}")

# ============================================================
# ۳. تحلیل وابستگی‌ها (Dependency Analysis)
# ============================================================

def check_dependencies():
    print("\n" + "=" * 60)
    print("🔍 تحلیل وابستگی‌ها (Dependencies)")
    print("=" * 60)
    
    try:
        result = subprocess.run(
            ['pip', 'list', '--outdated'],
            capture_output=True,
            text=True
        )
        print("📦 کتابخانه‌های قدیمی:")
        for line in result.stdout.split('\n')[2:]:
            if line.strip():
                print(f"  {line.strip()}")
    except:
        print("⚠️ امکان بررسی کتابخانه‌ها وجود ندارد")

# ============================================================
# ۴. تحلیل کد مرده (Dead Code)
# ============================================================

def check_dead_code():
    print("\n" + "=" * 60)
    print("🔍 تحلیل کد مرده (Dead Code)")
    print("=" * 60)
    
    try:
        import vulture
        for file in FILES_TO_ANALYZE:
            file_path = PROJECT_PATH / file
            if not file_path.exists():
                continue
            result = subprocess.run(
                ['vulture', str(file_path)],
                capture_output=True,
                text=True
            )
            if result.stdout:
                print(f"⚠️ {file}: کد مرده شناسایی شد")
                print(result.stdout[:200])
            else:
                print(f"✅ {file}: بدون کد مرده")
    except:
        print("⚠️ vulture نصب نیست. نصب با: pip install vulture")

# ============================================================
# ۵. تحلیل پیچیدگی (Complexity Analysis)
# ============================================================

def check_complexity():
    print("\n" + "=" * 60)
    print("🔍 تحلیل پیچیدگی (Cyclomatic Complexity)")
    print("=" * 60)
    
    try:
        import radon
        from radon.complexity import cc_rank, cc_visit
        from radon.metrics import h_visit, mi_visit
        
        for file in FILES_TO_ANALYZE:
            file_path = PROJECT_PATH / file
            if not file_path.exists():
                continue
            
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
            
            complexity = cc_visit(code)
            maintainability = mi_visit(code, multi=True)
            
            print(f"\n📊 {file}:")
            print(f"  - پیچیدگی متوسط: {sum(c.complexity for c in complexity) / len(complexity) if complexity else 0:.1f}")
            print(f"  - قابلیت نگهداری: {maintainability:.1f}%")
            
            for block in complexity:
                if block.complexity > 10:
                    print(f"  ⚠️ تابع {block.name}: پیچیدگی {block.complexity}")
    except:
        print("⚠️ radon نصب نیست. نصب با: pip install radon")

# ============================================================
# ۶. اجرای اصلی
# ============================================================

def main():
    print("=" * 60)
    print("🔬 تحلیلگر کد FMCG Enterprise")
    print("=" * 60)
    print(f"📁 مسیر پروژه: {PROJECT_PATH}")
    
    check_syntax()
    check_imports()
    check_dependencies()
    check_dead_code()
    check_complexity()
    
    print("\n" + "=" * 60)
    print("✅ تحلیل کامل شد!")
    print("=" * 60)

if __name__ == '__main__':
    main()