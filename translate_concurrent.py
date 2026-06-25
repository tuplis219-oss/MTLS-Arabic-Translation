#!/usr/bin/env python3
"""
Concurrent translation script for MTLS Arabic translation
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
MAX_WORKERS = 5  # Number of concurrent translations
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

def translate_novel(novel_dir: Path, output_dir: Path) -> List[Dict[str, Any]]:
    """Translate all chapters in a novel directory"""

    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)

    # Get all chapter files
    chapter_files = sorted(novel_dir.glob("*.txt"))

    print(f"Found {len(chapter_files)} chapters to translate")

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

                if result["success"]:
                    print(f"✓ Translated: {result['chapter']}")
                else:
                    print(f"✗ Failed: {result['chapter']} - {result['error']}")
            except Exception as e:
                print(f"✗ Exception: {chapter_file.name} - {str(e)}")
                results.append({
                    "chapter": chapter_file.name,
                    "translation": None,
                    "success": False,
                    "error": str(e)
                })

    return results

def main():
    """Main function"""

    # Define paths
    novel_dir = Path(r"D:\日文轻小说\001_デッドエンドから始まる物語")
    output_dir = Path(r"D:\MTLS_Integrated\output\001_デッドエンドから始まる物語_AR")
    log_path = output_dir / "translation_log.txt"

    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)

    # Log progress to file
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("بدء الترجمة المتزامنة\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"مجلد الرواية: {novel_dir}\n")
        f.write(f"مجلد الإخراج: {output_dir}\n")
        f.write(f"عدد العمال: {MAX_WORKERS}\n\n")

    # Translate novel
    results = translate_novel(novel_dir, output_dir)

    # Calculate statistics
    total = len(results)
    successful = sum(1 for r in results if r["success"])
    failed = total - successful

    # Log statistics
    with open(log_path, "a", encoding="utf-8") as f:
        f.write("\n" + "=" * 60 + "\n")
        f.write("إحصائيات الترجمة\n")
        f.write("=" * 60 + "\n")
        f.write(f"إجمالي الفصول: {total}\n")
        f.write(f"الناجحة: {successful}\n")
        f.write(f"الفاشلة: {failed}\n")
        f.write(f"معدل النجاح: {successful/total*100:.1f}%\n")
        f.write("=" * 60 + "\n")

    # Save results
    results_path = output_dir / "translation_results.json"
    with open(results_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    # Log completion
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"\nتم حفظ النتائج في: {results_path}\n")

    print("Translation completed!")
    print(f"Log saved to: {log_path}")
    print(f"Results saved to: {results_path}")

if __name__ == "__main__":
    main()
