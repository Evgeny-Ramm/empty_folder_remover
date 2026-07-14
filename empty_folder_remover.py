#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# empty_folder_remover.py
# Удаление пустых папок с цветным выводом.

import os
import argparse
from colorama import init, Fore, Style

init(autoreset=True)

def delete_empty_folders(path, dry_run=False, recursive=True):
    deleted = 0
    if recursive:
        for root, dirs, files in os.walk(path, topdown=False):
            if not os.listdir(root):
                if dry_run:
                    print(f"{Fore.YELLOW}[DRY RUN] Удалил бы: {root}{Style.RESET_ALL}")
                else:
                    os.rmdir(root)
                    print(f"{Fore.GREEN}Удалено: {root}{Style.RESET_ALL}")
                    deleted += 1
    else:
        for item in os.listdir(path):
            full_path = os.path.join(path, item)
            if os.path.isdir(full_path) and not os.listdir(full_path):
                if dry_run:
                    print(f"{Fore.YELLOW}[DRY RUN] Удалил бы: {full_path}{Style.RESET_ALL}")
                else:
                    os.rmdir(full_path)
                    print(f"{Fore.GREEN}Удалено: {full_path}{Style.RESET_ALL}")
                    deleted += 1
    return deleted

def main():
    parser = argparse.ArgumentParser(description="удаление пустых папок")
    parser.add_argument("path", help="путь к папке")
    parser.add_argument("-r", "--recursive", action="store_true", help="рекурсивный обход")
    parser.add_argument("--dry-run", action="store_true", help="сухой прогон")
    args = parser.parse_args()

    if not os.path.isdir(args.path):
        print("Ошибка: папка не существует")
        return

    count = delete_empty_folders(args.path, args.dry_run, args.recursive)
    if args.dry_run:
        print(f"{Fore.CYAN}Найдено пустых папок: {count}{Style.RESET_ALL}")
    else:
        print(f"{Fore.CYAN}Удалено пустых папок: {count}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
