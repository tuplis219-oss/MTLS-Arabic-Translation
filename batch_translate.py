#!/usr/bin/env python3
"""
Batch translate all complete novels (150+ chapters)
"""

import os
import sys
import json
import requests
import concurrent.futures
from pathlib import Path
from typing import List, Dict, Any

# API Configuration
API_URL = "https://token-plan-cn.xiaomimimo.com/anthropic/v1/messages"
API_KEY = os.environ.get("MTLS_API_KEY", "")

# Translation settings
MAX_WORKERS = 5  # Number of concurrent translations per novel
MAX_TOKENS = 8192

# System prompt for Arabic translation
SYSTEM_PROMPT = """أنت مترجم ياباني-عربي محترف. مهمتك هي ترجمة النص الياباني التالي إلى العربية.

قواعد الترجمة:
1. اتجاه النص: من اليمين إلى اليسار (RTL)
2. استخدم علامات الترقيم العربية (، ؛ ؟)
3. استخدم اقتباسات «» للحوار
4. الأرقام: استخدم الأرقام الغربية (1, 2, 3)
5. أسماء الشخصيات: نقل صوتي من اليابانية إلى العربية
6. حافظ على نبرة وأسلوب الشخصيات
7. استخدم الفصحى في السرد، والعامية في الحوار حسب الشخصية
8. تجنب التكرار والביטויات الاصطناعية
9. اجعل الترجمة طبيعية تبدو كأنها مكتوبة أصلاً بالعربية
10. حافظ على فقرات النص الأصلية
11. ترجم جميع المحتوى دون اختصار أو حذف

النص المراد ترجمته:
"""

def translate_text(text: str, chapter_name: str) -> Dict[str, Any]:
    """Translate text using Claude API"""

    headers = {
        "x-api-key": API_KEY,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json; charset=utf-8"
    }

    data = {
        "model": "mimo-v2.5-pro",
        "max_tokens": MAX_TOKENS,
        "system": SYSTEM_PROMPT,
        "messages": [
            {
                "role": "user",
                "content": f"ترجم الفصل التالي إلى العربية:\n\n{text}"
            }
        ]
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data, timeout=300)
        response.raise_for_status()
        result = response.json()
        translation = result["content"][0]["text"]

        return {
            "chapter": chapter_name,
            "translation": translation,
            "success": True,
            "error": None
        }
    except Exception as e:
        return {
            "chapter": chapter_name,
            "translation": None,
            "success": False,
            "error": str(e)
        }

def translate_chapter(chapter_path: Path, output_dir: Path) -> Dict[str, Any]:
    """Translate a single chapter"""

    try:
        # Read chapter
        with open(chapter_path, "r", encoding="utf-8") as f:
            text = f.read()

        # Get chapter name
        chapter_name = chapter_path.stem

        # Translate
        result = translate_text(text, chapter_name)

        if result["success"]:
            # Save translation
            output_path = output_dir / f"{chapter_name}_AR.txt"
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(result["translation"])

            result["output_path"] = str(output_path)

        return result
    except Exception as e:
        return {
            "chapter": chapter_path.name,
            "translation": None,
            "success": False,
            "error": str(e)
        }

def translate_novel(novel_dir: Path, output_dir: Path) -> Dict[str, Any]:
    """Translate all chapters in a novel directory"""

    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)

    # Get all chapter files
    chapter_files = sorted(novel_dir.glob("*.txt"))

    # Translate chapters concurrently
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # Submit all translation tasks
        future_to_chapter = {
            executor.submit(translate_chapter, chapter_file, output_dir): chapter_file
            for chapter_file in chapter_files
        }

        # Process completed translations
        for future in concurrent.futures.as_completed(future_to_chapter):
            chapter_file = future_to_chapter[future]
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                results.append({
                    "chapter": chapter_file.name,
                    "translation": None,
                    "success": False,
                    "error": str(e)
                })

    # Calculate statistics
    total = len(results)
    successful = sum(1 for r in results if r["success"])
    failed = total - successful

    return {
        "novel": novel_dir.name,
        "total_chapters": total,
        "successful": successful,
        "failed": failed,
        "success_rate": successful / total * 100 if total > 0 else 0,
        "results": results
    }

def main():
    """Main function"""

    # Define paths
    novels_dir = Path(r"D:\日文轻小说")
    output_dir = Path(r"D:\MTLS_Integrated\output")

    # Find novels with 150+ chapters
    complete_novels = []
    for novel_dir in novels_dir.iterdir():
        if novel_dir.is_dir():
            chapter_count = len(list(novel_dir.glob("*.txt")))
            if chapter_count >= 150:
                complete_novels.append((novel_dir, chapter_count))

    # Sort by chapter count (descending)
    complete_novels.sort(key=lambda x: x[1], reverse=True)

    # Log progress
    log_path = output_dir / "batch_translation_log.txt"
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(log_path, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("بدء الترجمة المجمعة للروايات الكاملة\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"عدد الروايات الكاملة (150+ فصل): {len(complete_novels)}\n\n")
        f.write("الروايات المراد ترجمتها:\n")
        for i, (novel_dir, count) in enumerate(complete_novels, 1):
            f.write(f"{i}. {novel_dir.name} ({count} فصل)\n")
        f.write("\n")

    # Translate each novel
    all_results = []
    for i, (novel_dir, chapter_count) in enumerate(complete_novels, 1):
        novel_output_dir = output_dir / f"{novel_dir.name}_AR"

        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"\n{'=' * 60}\n")
            f.write(f"[{i}/{len(complete_novels)}] ترجمة: {novel_dir.name}\n")
            f.write(f"عدد الفصول: {chapter_count}\n")
            f.write(f"{'=' * 60}\n")

        # Translate novel
        result = translate_novel(novel_dir, novel_output_dir)
        all_results.append(result)

        # Log results
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"النتيجة: {result['successful']}/{result['total_chapters']} فصل ناجح\n")
            f.write(f"معدل النجاح: {result['success_rate']:.1f}%\n")
            if result['failed'] > 0:
                f.write(f"الفصول الفاشلة: {result['failed']}\n")

    # Final summary
    total_novels = len(all_results)
    total_chapters = sum(r['total_chapters'] for r in all_results)
    total_successful = sum(r['successful'] for r in all_results)
    total_failed = sum(r['failed'] for r in all_results)

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"\n{'=' * 60}\n")
        f.write("الملخص النهائي\n")
        f.write(f"{'=' * 60}\n")
        f.write(f"عدد الروايات: {total_novels}\n")
        f.write(f"إجمالي الفصول: {total_chapters}\n")
        f.write(f"الفصول الناجحة: {total_successful}\n")
        f.write(f"الفصول الفاشلة: {total_failed}\n")
        f.write(f"معدل النجاح الإجمالي: {total_successful/total_chapters*100:.1f}%\n")
        f.write(f"{'=' * 60}\n")

    # Save results
    results_path = output_dir / "batch_translation_results.json"
    with open(results_path, "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)

    print("Batch translation completed!")
    print(f"Log saved to: {log_path}")
    print(f"Results saved to: {results_path}")

if __name__ == "__main__":
    main()
