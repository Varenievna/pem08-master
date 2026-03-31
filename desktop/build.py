"""
Скрипт сборки .exe файла для Windows
"""
import os
import sys
import subprocess
import shutil
from pathlib import Path


def build_exe():
    """Собрать .exe файл"""
    print("=" * 60)
    print("🔨 СБОРКА DESKTOP ПРИЛОЖЕНИЯ")
    print("=" * 60)
    
    # Текущая директория
    current_dir = Path(__file__).parent
    
    # Проверяем наличие PyInstaller
    print("\n📦 Проверка PyInstaller...")
    try:
        import PyInstaller
        print(f"   ✓ PyInstaller {PyInstaller.__version__}")
    except ImportError:
        print("   ✗ PyInstaller не установлен")
        print("   Установка: pip install pyinstaller")
        sys.exit(1)
    
    # Имя приложения
    app_name = "CompetitorMonitor"
    
    # Параметры PyInstaller
    pyinstaller_args = [
        "pyinstaller",
        "--name", app_name,
        "--onefile",           # Один .exe файл
        "--windowed",          # Без консоли
        "--noconfirm",         # Перезаписывать без подтверждения
        "--clean",             # Очистить кеш
        
        # Иконка (если есть)
        # "--icon", "icon.ico",
        
        # Добавляем файлы
        "--add-data", f"styles.py{os.pathsep}.",
        "--add-data", f"api_client.py{os.pathsep}.",
        
        # Скрытые импорты
        "--hidden-import", "PyQt6",
        "--hidden-import", "PyQt6.QtCore",
        "--hidden-import", "PyQt6.QtWidgets",
        "--hidden-import", "PyQt6.QtGui",
        "--hidden-import", "requests",
        
        # Главный файл
        "main.py"
    ]
    
    target_hint = f"{app_name}.exe" if sys.platform.startswith("win") else app_name
    print(f"\n🚀 Запуск сборки: {target_hint}")
    print("-" * 60)
    
    # Запускаем PyInstaller
    result = subprocess.run(pyinstaller_args, cwd=current_dir)
    
    if result.returncode == 0:
        dist_dir = current_dir / "dist"
        win_path = dist_dir / f"{app_name}.exe"
        mac_app_path = dist_dir / f"{app_name}.app"
        unix_path = dist_dir / app_name

        artifact = None
        if win_path.exists():
            artifact = win_path
        elif mac_app_path.exists():
            artifact = mac_app_path
        elif unix_path.exists():
            artifact = unix_path

        if artifact:
            size_mb = 0.0
            if artifact.is_file():
                size_mb = artifact.stat().st_size / (1024 * 1024)

            print("\n" + "=" * 60)
            print("✅ СБОРКА ЗАВЕРШЕНА УСПЕШНО!")
            print("=" * 60)
            print(f"\n📁 Артефакт: {artifact}")
            if size_mb > 0:
                print(f"📊 Размер: {size_mb:.1f} MB")

            print("\n💡 Для запуска:")
            print("   1. Backend (run.py лежит в КОРНЕ проекта, не в desktop/):")
            print("      cd .. && python run.py")
            print("      или из корня: python run.py")
            if artifact.suffix == ".app":
                print(f"   2. Откройте {artifact.name}")
            else:
                print(f"   2. Запустите {artifact.name}")
        else:
            print("\n❌ Ошибка: артефакт сборки не найден в папке dist/")
    else:
        print("\n❌ Ошибка сборки")
        sys.exit(1)


def clean():
    """Очистить артефакты сборки"""
    current_dir = Path(__file__).parent
    
    dirs_to_remove = ["build", "dist", "__pycache__"]
    files_to_remove = ["*.spec"]
    
    print("🧹 Очистка артефактов сборки...")
    
    for dir_name in dirs_to_remove:
        dir_path = current_dir / dir_name
        if dir_path.exists():
            shutil.rmtree(dir_path)
            print(f"   Удалено: {dir_name}/")
    
    for pattern in files_to_remove:
        for file in current_dir.glob(pattern):
            file.unlink()
            print(f"   Удалено: {file.name}")
    
    print("✓ Очистка завершена")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "clean":
        clean()
    else:
        build_exe()

