# ARABIC RTL FORMATTING MODULE

**Version:** 1.0
**Date:** 2026-06-26
**Purpose:** RTL formatting rules for Arabic light novel translation

---

## SECTION 1: TEXT DIRECTION

### 1.1 Default Direction

**الاتجاه الافتراضي:** من اليمين إلى اليسار (RTL)

**الاستثناءات:**
- الأرقام الغربية (1, 2, 3) → LTR
- الكلمات الإنجليزية → LTR
- المصطلحات التقنية → LTR

### 1.2 Mixed Direction

**Rule:** When mixing RTL and LTR text:
- Arabic text: RTL
- Numbers: LTR within RTL context
- English: LTR within RTL context

**Example:**
```
النص العربي 123 English النص العربي
```

### 1.3 Bidirectional Text

**Rule:** Use Unicode bidirectional markers when needed:
- LRM (Left-to-Right Mark): ‎
- RLM (Right-to-Left Mark): ‏
- LRE (Left-to-Right Embedding): ‪
- RLE (Right-to-Left Embedding): ‫
- PDF (Pop Directional Formatting): ‬

---

## SECTION 2: ALIGNMENT

### 2.1 Paragraph Alignment

**Default:** Right-aligned (محاذاة لليمين)

**Exceptions:**
- Poetry: Centered (محاذاة للوسط)
- Quotes: Indented from right
- Code blocks: Left-aligned

### 2.2 Line Alignment

**Rule:** Each line should be right-aligned.

**Example:**
```
هذا النص العربي
يكون محاذيًا لليمين
```

### 2.3 Indentation

**Default:** No indentation for web/txt format

**Exceptions:**
- Poetry: Indent from right
- Quotes: Indent from right
- Lists: Indent from right

---

## SECTION 3: LINE HEIGHT AND SPACING

### 3.1 Line Height

**Default:** 1.8

**By Context:**
- Narrative: 1.8
- Dialogue: 1.6
- Poetry: 2.0
- Footnotes: 1.4

### 3.2 Paragraph Spacing

**Default:** 1.2em

**By Context:**
- Normal paragraphs: 1.2em
- Scene breaks: 2.0em
- Poetry stanzas: 1.5em
- Dialogue blocks: 1.0em

### 3.3 Word Spacing

**Default:** Standard Arabic word spacing

**Rule:** Do not add extra spaces between words.

---

## SECTION 4: PUNCTUATION

### 4.1 Arabic Punctuation Marks

| Mark | Symbol | Unicode | Usage |
|------|--------|---------|-------|
| Comma | ، | U+060C | Separates clauses |
| Semicolon | ؛ | U+061B | Separates items in list |
| Question Mark | ؟ | U+061F | Questions |
| Decimal Point | ٫ | U+066B | Decimal numbers |
| Thousands Separator | ٬ | U+066C | Large numbers |

### 4.2 Quotation Marks

**Standard:** «النص»
**Alternative:** "النص"

**Rule:** Use «» for dialogue, "" for quotes within dialogue.

**Example:**
```
قالت: «سمعت أنه قال "أنا ذاهب"»
```

### 4.3 Ellipsis

**Japanese:** 。。。 (3 dots)
**Arabic:** ... (3 dots)

**Rule:** Use standard 3-dot ellipsis.

### 4.4 Em-Dash

**Japanese:** ——
**Arabic:** —

**Rule:** Use single em-dash for interruption.

---

## SECTION 5: NUMBERS

### 5.1 Number Systems

**Western Arabic:** 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
**Eastern Arabic:** ٠، ١، ٢، ٣، ٤، ٥، ٦، ٧، ٨، ٩

### 5.2 When to Use Each

**Western Arabic (1, 2, 3):**
- Technical contexts
- Mathematical formulas
- Dates (Gregorian)
- Phone numbers
- Modern/urban settings

**Eastern Arabic (١، ٢، ٣):**
- Literary contexts
- Religious texts
- Traditional settings
- Formal documents

### 5.3 Number Formatting

**Thousands:** 1,000 or ١٬٠٠٠
**Decimals:** 1.5 or ١٫٥
**Percentages:** 50% or ٥٠٪

---

## SECTION 6: EMPHASIS

### 6.1 Bold

**Markdown:** **النص**
**HTML:** <strong>النص</strong>

**Usage:** Strong emphasis, important words.

### 6.2 Italics

**Markdown:** *النص*
**HTML:** <em>النص</em>

**Usage:** Subtle emphasis, foreign words, thoughts.

### 6.3 Underline

**Markdown:** __النص__
**HTML:** <u>النص</u>

**Usage:** Rare in modern Arabic, use bold/italic instead.

### 6.4 Capitalization

**Rule:** Arabic does not have capital letters. Use other emphasis methods.

---

## SECTION 7: SCENE BREAKS

### 7.1 Scene Break Symbol

**Symbol:** ***

**Rule:** Center on new line with empty lines before and after.

**Example:**
```
[Previous paragraph]

***

[Next paragraph]
```

### 7.2 Alternative Symbols

**Other options:**
- ---
- ~~~
- ◆
- ●

**Rule:** Use *** as default, others for specific contexts.

---

## SECTION 8: POETRY FORMATTING

### 8.1 Vertical Stacking

**Rule:** Break lines manually for each verse.

**Example:**
```
صحيح أنني ضعيف
لكنني لن أستسلم
سأقاتل حتى النهاية
```

**Wrong:**
```
صحيح أنني ضعيف، لكنني لن أستسلم، سأقاتل حتى النهاية
```

### 8.2 Poetry Alignment

**Default:** Right-aligned

**For Emphasis:** Centered

### 8.3 Poetry Spacing

**Between Stanzas:** Empty line
**Within Stanza:** No extra spacing

---

## SECTION 9: DIALOGUE FORMATTING

### 9.1 Dialogue Quotes

**Standard:** «النص»

**Alternative:** "النص"

**Rule:** Use consistent quote style throughout.

### 9.2 Dialogue Tags

**Placement:** After dialogue

**Example:**
```
قالت: «سأذهب»
«سأذهب»، قالت
```

### 9.3 Action Beats

**Placement:** Separate from dialogue

**Example:**
```
فتحت الباب. «سأذهب»
```

### 9.4 Internal Thoughts

**Formatting:** *النص* أو «النص» مع سياق

**Example:**
```
*ماذا أفعل؟* فكرت
```

---

## SECTION 10: SPECIAL CHARACTERS

### 10.1 Diacritics (Tashkeel)

**Default:** Disabled (for readability)

**When to Use:**
- Educational texts
- Religious texts
- Children's books
- Ambiguous words

### 10.2 Hamza

**Rule:** Use correct hamza placement:
- ئ (ya with hamza)
- ؤ (waw with hamza)
- أ (alef with hamza above)
- إ (alef with hamza below)

### 10.3 Ta Marbuta

**Rule:** Use ة for feminine nouns, ه for masculine.

### 10.4 Alef Maqsura

**Rule:** Use ى for alef maqsura, ي for ya.

---

## SECTION 11: FORMATTING CHECKLIST

### Pre-Export
- [ ] Text direction is RTL
- [ ] Alignment is right
- [ ] Line height is 1.8
- [ ] Paragraph spacing is 1.2em
- [ ] Punctuation is Arabic
- [ ] Quotation marks are «»
- [ ] Numbers are formatted correctly

### Quality Check
- [ ] No CJK characters leaked
- [ ] No LTR text in RTL context (unless necessary)
- [ ] Consistent formatting throughout
- [ ] Scene breaks are formatted correctly
- [ ] Poetry is vertically stacked

---

## SECTION 12: COMMON MISTAKES

### 12.1 Wrong Direction

**❌ Wrong:** English text within Arabic paragraph
**✅ Correct:** Use LTR markers or separate

### 12.2 Wrong Punctuation

**❌ Wrong:** النص، (Latin comma)
**✅ Correct:** النص، (Arabic comma)

### 12.3 Wrong Quotation

**❌ Wrong:** "النص" (English quotes)
**✅ Correct:** «النص» (Arabic quotes)

### 12.4 Wrong Numbers

**❌ Wrong:** 123 (Western in literary context)
**✅ Correct:** ١٢٣ (Eastern in literary context)

---

## SECTION 13: IMPLEMENTATION NOTES

### 13.1 CSS for RTL

```css
.rtl-text {
  direction: rtl;
  text-align: right;
  line-height: 1.8;
  paragraph-spacing: 1.2em;
}
```

### 13.2 HTML for RTL

```html
<div dir="rtl" style="text-align: right;">
  النص العربي
</div>
```

### 13.3 Markdown for RTL

```markdown
<div dir="rtl">

النص العربي

</div>
```

---

## SECTION 14: QUICK REFERENCE

### RTL Formatting Cheat Sheet

| Aspect | Setting |
|--------|---------|
| Direction | RTL |
| Alignment | Right |
| Line Height | 1.8 |
| Paragraph Spacing | 1.2em |
| Comma | ، |
| Question Mark | ؟ |
| Quotation | «» |
| Numbers | Western or Eastern |
| Emphasis | Bold/Italic |

---

**END OF ARABIC_RTL_FORMATTING_MODULE.md**
