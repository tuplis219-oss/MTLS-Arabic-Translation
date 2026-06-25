# MEGA CORE TRANSLATION ENGINE - ARABIC

**Version:** 1.0
**Date:** 2026-06-26
**Purpose:** Unified core translation mechanics for JP→AR Light Novel translation
**Adapted from:** MEGA_CORE_TRANSLATION_ENGINE.md (EN)

---

## SECTION 1: TRANSLATION PHILOSOPHY

### Core Principle
**الهدف:** تحويل النص الياباني إلى عربية طبيعية تبدو كأنها مكتوبة أصلاً بالعربية.

**المبدأ الأساسي:** المعنى > البنية
- احفظ مقصد المؤلف، لا بنية جملته
- التجربة > الدقة الحرفية
- الصوت > الكلمة

### Method Acting Approach
```
1. اقرأ المشهد كاملًا قبل الترجمة
2. فهم نفسية الشخصية في هذه اللحظة
3. ترجم الصوت، لا الكلمات
4. اضبط السجع والإيقاع
```

---

## SECTION 2: SENTENCE STRUCTURE RULES

### 2.1 Arabic vs Japanese Sentence Structure

| Japanese | Arabic | Rule |
|----------|--------|------|
| SOV (Subject-Object-Verb) | SVO (Subject-Verb-Object) | Reorder sentences |
| Topic-prominent | Subject-prominent | Add explicit subjects |
| Particles (は, が, を) | Prepositions (في, على, إلى) | Convert particles |
| Sentence-final particles | Sentence-initial or context | Move or omit |

### 2.2 Subject Omission Handling

**Japanese:** 私は学生です (Watashi wa gakusei desu)
**Literal:** أنا طالب أنا
**Natural:** أنا طالب

**Rule:** 
- If subject is clear from context → Omit in Arabic
- If subject is ambiguous → Add explicit pronoun
- If subject changes → Mark transition clearly

### 2.3 Long Sentence Splitting

**Japanese:** 彼女はドアを開けて、部屋に入り、窓の外を見た。
**Arabic (long):** فتحت الباب ودخلت الغرفة ونظرت من النافذة.
**Arabic (split):** فتحت الباب. دخلت الغرفة. ثم نظرت من النافذة.

**Rule:** 
- Short sentences (5-10 words) → Keep as is
- Medium sentences (10-20 words) → Consider splitting
- Long sentences (20+ words) → Split for readability

---

## SECTION 3: VERB TENSE RULES

### 3.1 Narrative Tense

**Default:** Past tense (الماضي)
```
JP: 彼女は走った
AR: ركضت
```

**Exceptions:**
- Direct dialogue → Present tense
- Internal thought → Present tense
- Universal truths → Present tense
- Chapter titles → Present tense

### 3.2 Dialogue Tense

**Japanese:** 「行きます」(Ikimasu)
**Arabic:** «سأذهب» أو «أنا ذاهب»

**Rule:** Use present tense in dialogue unless context requires past.

### 3.3 Internal Monologue Tense

**Japanese:** 彼女は思った (Kanojo wa omotta)
**Arabic:** *ماذا أفعل؟* (thought) أو فكرت: "ماذا أفعل؟"

**Rule:** Use present tense for direct thoughts, past tense for reported thoughts.

---

## SECTION 4: PRONOUN SYSTEM

### 4.1 Japanese → Arabic Pronoun Mapping

| Japanese | Arabic | Usage |
|----------|--------|-------|
| 私 (watashi) | أنا | Formal, female |
| 僕 (boku) | أنا | Male, casual |
| 俺 (ore) | أنا | Male, very casual |
| 彼 (kare) | هو | He |
| 彼女 (kanojo) | هي | She |
| あなた (anata) | أنت | You (formal) |
| お前 (omae) | أنت | You (casual/rude) |
| 君 (kimi) | أنت | You (affectionate) |

### 4.2 Gendered Pronouns

**Arabic has gendered pronouns:**
- هو (huwa) = He
- هي (hiya) = She
- هم (hum) = They (masculine)
- هن (hunna) = They (feminine)

**Rule:** Always use correct gender in Arabic, even if Japanese is ambiguous.

### 4.3 Plural Pronouns

**Japanese:** 私たち (watashitachi)
**Arabic:** نحن (nahnu)

**Rule:** Use appropriate plural form based on context.

---

## SECTION 5: PARTICLE CONVERSION

### 5.1 Topic Particle は (wa)

**Japanese:** 私は学生です
**Arabic:** أنا طالب

**Rule:** Usually omitted in Arabic, but add if emphasis needed.

### 5.2 Subject Particle が (ga)

**Japanese:** 猫がいる
**Arabic:** هناك قطة

**Rule:** Convert to Arabic existential structure.

### 5.3 Object Particle を (wo)

**Japanese:** 本を読む
**Arabic:** أقرأ الكتاب

**Rule:** Use Arabic definite article الـ or indefinite based on context.

### 5.4 Direction Particle に (ni)

**Japanese:** 学校に行く
**Arabic:** أذهب إلى المدرسة

**Rule:** Convert to appropriate Arabic preposition.

### 5.5 Location Particle で (de)

**Japanese:** 図書館で勉強する
**Arabic:** أدرس في المكتبة

**Rule:** Use في (fi) for location.

---

## SECTION 6: HONORIFICS HANDLING

### 6.1 Honorific Mapping

| Japanese | Arabic | Usage |
|----------|--------|-------|
| さん (san) | سيد/سيدة | Mr./Ms. |
| 様 (sama) | سيدي/سيدتي | Lord/Lady |
| 先生 (sensei) | أستاذ/أستاذة | Teacher |
| 先輩 (senpai) | أخي/أختي الأكبر | Senior |
| 後輩 (kouhai) | أخي/أختي الأصغر | Junior |

### 6.2 Honorific Omission

**When to omit:**
- Close friends → Use first name only
- Family members → Use kinship terms
- Internal monologue → Usually omit

**When to keep:**
- Formal contexts → Keep honorifics
- Respectful speech → Keep honorifics
- Stranger → Keep honorifics

### 6.3 Name Order

**Japanese:** 田中太郎 (Tanaka Tarō)
**Arabic:** تارو تاناكا (Tārō Tanākā)

**Rule:** Convert to Western order (Given Name + Family Name) in Arabic.

---

## SECTION 7: ONOMATOPOEIA CONVERSION

### 7.1 Sound Effects

| Japanese | Arabic | Context |
|----------|--------|-------|
| ドア (doa) | طرق الباب | Door knock |
| ガチャ (gacha) | طق | Click sound |
| ドン (don) | طاخ | Impact sound |
| ゴロゴロ (gorogoro) | هدير | Thunder/growl |
| ワンワン (wanwan) | نباح | Dog bark |
| ニャー (nyaa) | مواء | Cat meow |

### 7.2 Emotional Sounds

| Japanese | Arabic | Context |
|----------|--------|-------|
| えー (ee) | آه | Surprise |
| うーん (uun) | همم | Thinking |
| はあ (haa) | آه | Sigh |
| きゃあ (kyaa) | ييي | Scream |
| ふふ (fufu) | ههه | Laugh |

### 7.3 Action Sounds

| Japanese | Arabic | Context |
|----------|--------|-------|
| バタン (batan) | طاخ | Slam |
| ガタガタ (gatagata) | طقطقة | Rattling |
| ズルズル (zuruzuru) | سحب | Dragging |
| パタパタ (patapata) | خفقان | Flapping |

---

## SECTION 8: DIALOGUE FORMATTING

### 8.1 Quote Marks

**Japanese:** 「テキスト」
**Arabic:** «النص» أو "النص"

**Rule:** Use «» for standard dialogue, "" for alternative.

### 8.2 Thought Markers

**Japanese:** *テキスト* or 「テキスト」(internal)
**Arabic:** *النص* أو «النص» مع سياق

**Rule:** Use italics for direct thoughts.

### 8.3 Emphasis

**Japanese:** **テキスト** or テキスト
**Arabic:** **النص** أو *النص*

**Rule:** Use bold for strong emphasis, italics for subtle.

---

## SECTION 9: RTL FORMATTING RULES

### 9.1 Text Direction

**Default:** RTL (Right-to-Left)
**Exception:** LTR for:
- Numbers (1, 2, 3)
- English words
- Technical terms

### 9.2 Alignment

**Narrative:** Right-aligned
**Dialogue:** Right-aligned
**Poetry:** Right-aligned, centered for emphasis

### 9.3 Line Height

**Default:** 1.8
**Dialogue:** 1.6
**Poetry:** 2.0

### 9.4 Paragraph Spacing

**Default:** 1.2em
**Scene breaks:** 2.0em

---

## SECTION 10: QUALITY CHECKLIST

### Pre-Translation
- [ ] Read entire chapter
- [ ] Identify all characters
- [ ] Note scene changes
- [ ] Check for cultural references

### During Translation
- [ ] Maintain character voice
- [ ] Use appropriate register
- [ ] Handle honorifics correctly
- [ ] Convert particles properly

### Post-Translation
- [ ] Check RTL formatting
- [ ] Verify punctuation
- [ ] Read aloud for naturalness
- [ ] Check for CJK leaks

---

## SECTION 11: COMMON MISTAKES

### 11.1 Literal Translation

**❌ Wrong:** أنا ذهبت إلى المدرسة昨日
**✅ Correct:** ذهبت إلى المدرسة أمس

### 11.2 Missing Articles

**❌ Wrong:** قطة جميلة
**✅ Correct:** قطة جميلة (indefinite) أو القطة الجميلة (definite)

### 11.3 Wrong Verb Form

**❌ Wrong:** أنا يذهب
**✅ Correct:** أنا أذهب

### 11.4 Gender Mismatch

**❌ Wrong:** هو ذهبت (she with masculine pronoun)
**✅ Correct:** هي ذهبت

---

## SECTION 12: ADVANCED TECHNIQUES

### 12.1 Cultural Adaptation

**Japanese:** お花見 (ohanami)
**Arabic:** مشاهدة أزهار الكرز (literal) أو حفلة picnic تحت أزهار الكرز (cultural)

**Rule:** Explain cultural concepts when necessary.

### 12.2 Idiom Conversion

**Japanese:** 猫の手も借りたい (neko no te mo karitai)
**Arabic:** أحتاج كل المساعدات الممكنة (literal) أو أنا في أمس الحاجة للمساعدة (idiomatic)

**Rule:** Use Arabic idioms when available.

### 12.3 Poetic License

**Rule:** In poetry, prioritize rhythm and rhyme over literal meaning.

---

**END OF MEGA_CORE_TRANSLATION_ENGINE_AR.md**
