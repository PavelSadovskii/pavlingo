#!/usr/bin/env python3
"""
Builds the 100% standalone GitHub Pages Static PWA bundle into ./docs/
- Exports all courses, JKU AI tracks, grammar drills, vocabulary, chat scenarios,
  and B2-C1 Academic Writing tasks into docs/seed_data.json
- Copies all static/ files into docs/
- Adds .nojekyll so GitHub Pages serves ES modules and JSON cleanly
"""

import json
import os
import shutil
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
DOCS_DIR = os.path.join(BASE_DIR, "docs")

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from backend.seed_data.de_starter import DE_EXERCISES, DE_TOPICS, DE_VOCABULARY
from backend.seed_data.en_a2_expanded import A2_EXTRA_EXERCISES, A2_EXTRA_TOPICS, A2_EXTRA_VOCABULARY
from backend.seed_data.en_collocations_idioms import EXPANDED_COLLOCATIONS_IDIOMS
from backend.seed_data.en_courses import EN_EXERCISES, EN_TOPICS
from backend.seed_data.en_expanded_units import EXPANDED_EN_EXERCISES, EXPANDED_EN_TOPICS, EXPANDED_EN_VOCABULARY
from backend.seed_data.en_extra_drills import EXTRA_DRILLS
from backend.seed_data.en_mega_drills_1 import MEGA_DRILLS_PART1
from backend.seed_data.en_mega_drills_2 import MEGA_DRILLS_PART2
from backend.seed_data.en_jku_ai import JKU_EXERCISES, JKU_TOPICS
from backend.seed_data.en_lexical_units import LEXICAL_EXERCISES, LEXICAL_TOPICS, LEXICAL_VOCABULARY
from backend.seed_data.en_c2_units import C2_EXERCISES, C2_TOPICS, C2_VOCABULARY
from backend.seed_data.en_scenarios import SCENARIOS
from backend.seed_data.en_vocab import EN_VOCABULARY
from backend.seed_data.en_unit_vocab import UNIT_STARTER_VOCABULARY
from backend.seed_data.en_oxford_decks import OXFORD_DECK_VOCABULARY
from backend.seed_data.en_oxford_mega import OXFORD_MEGA_VOCABULARY
from backend.seed_data.textbook_chapters import TEXTBOOK_CHAPTERS
from backend.seed_data.writing_tasks import ACADEMIC_PHRASEBANK, WRITING_TASKS


def build() -> None:
    if os.path.exists(DOCS_DIR):
        shutil.rmtree(DOCS_DIR)
    shutil.copytree(STATIC_DIR, DOCS_DIR)

    raw_vocab = (
        UNIT_STARTER_VOCABULARY
        + A2_EXTRA_VOCABULARY
        + EN_VOCABULARY
        + EXPANDED_EN_VOCABULARY
        + EXPANDED_COLLOCATIONS_IDIOMS
        + LEXICAL_VOCABULARY
        + C2_VOCABULARY
        + OXFORD_DECK_VOCABULARY
        + OXFORD_MEGA_VOCABULARY
        + DE_VOCABULARY
    )
    seen_vocab = set()
    deduped_vocab = []
    for v in raw_vocab:
        vk = (v["language_code"], v["term"].strip().lower())
        if vk in seen_vocab:
            continue
        seen_vocab.add(vk)
        deduped_vocab.append(v)

    seed = {
        "topics": EN_TOPICS + A2_EXTRA_TOPICS + EXPANDED_EN_TOPICS + JKU_TOPICS + LEXICAL_TOPICS + C2_TOPICS + DE_TOPICS,
        "exercises": (
            EN_EXERCISES
            + A2_EXTRA_EXERCISES
            + EXPANDED_EN_EXERCISES
            + JKU_EXERCISES
            + DE_EXERCISES
            + EXTRA_DRILLS
            + MEGA_DRILLS_PART1
            + MEGA_DRILLS_PART2
            + LEXICAL_EXERCISES
            + C2_EXERCISES
        ),
        "vocabulary": deduped_vocab,
        "scenarios": SCENARIOS,
        "writing_tasks": WRITING_TASKS,
        "academic_phrasebank": ACADEMIC_PHRASEBANK,
        "textbook_chapters": TEXTBOOK_CHAPTERS,
    }
    seed_path = os.path.join(DOCS_DIR, "seed_data.json")
    with open(seed_path, "w", encoding="utf-8") as f:
        json.dump(seed, f, ensure_ascii=False, indent=2)

    # Prevent GitHub Pages Jekyll from ignoring files
    open(os.path.join(DOCS_DIR, ".nojekyll"), "w").close()

    print(
        f"Built GitHub Pages bundle in ./docs/ "
        f"({len(seed['topics'])} topics, {len(seed['exercises'])} exercises, "
        f"{len(seed['vocabulary'])} vocab cards, {len(seed['writing_tasks'])} writing tasks)"
    )


if __name__ == "__main__":
    build()
