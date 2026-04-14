#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Удаление пустых папок.
Рекурсивно обходит указанную директорию и удаляет все пустые подпапки.
"""

import os
import argparse
import sys

def delete_empty_folders(path, dry_run=False):
    """
    Рекурсивно удаляет пустые папки внутри path.
    Возвращает количество удалённых папок.
    Если dry_run=True, только выводит, что было бы удалено.
    """
    deleted_count = 0
    # Обход снизу вверх: сначала обрабатываем самые глубокие папки
    for root, dirs, files in os.walk(path, topdown=False):
        # Проверяем, пуста ли текущая папка (root)
        # os.listdir(root) возвращает список имён файлов/папок внутри root
        if not os.listdir(root):
            # Папка пуста
            if dry_run:
                print(f"[DRY RUN] Удалил бы: {root}")
            else:
                os.rmdir(root)
                print(f"Удалено: {root}")
                deleted_count += 1
    return deleted_count

def main():
    parser = argparse.ArgumentParser(
        description="Рекурсивно удаляет все пустые папки внутри указанной директории."
    )
    parser.add_argument("directory", help="Путь к директории, в которой нужно удалить пустые папки")
    parser.add_argument("--dry-run", action="store_true",
                        help="Показать, что будет удалено, без реального удаления")
    args = parser.parse_args()

    # Проверяем, существует ли указанная директория
    if not os.path.isdir(args.directory):
        print(f"Ошибка: '{args.directory}' не является директорией или не существует.")
        sys.exit(1)

    print(f"Поиск пустых папок в {args.directory}...")
    count = delete_empty_folders(args.directory, dry_run=args.dry_run)

    if args.dry_run:
        print(f"Найдено пустых папок: {count}")
    else:
        print(f"Удалено пустых папок: {count}")

if __name__ == "__main__":
    main()
