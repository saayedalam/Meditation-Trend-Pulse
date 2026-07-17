# 🧘 Final Reflections | Meditation Trend Pulse
import os
from datetime import datetime

import streamlit as st

# ⬇️ Shared UI helpers
from utils.ui import (
    inject_app_theme,
    page_header,
    render_card,
    space,
    last_updated_from_file,
    soft_date_span,
    # palette + footer
    CHAKRA_HEART,
    CHAKRA_SOLAR_PLEXUS,
    CHAKRA_SACRAL,
    CHAKRA_ROOT,
    CHAKRA_CROWN,
    CHAKRA_THROAT,
    render_site_footer,
    # context manager for card width
    card_width,
)

from utils.home_ui import render_home_author_card

# ─────────────────────────────────────────────────────────────
# 🔧 Page settings + theme
# ─────────────────────────────────────────────────────────────
st.set_page_config(page_title="Final Reflections | Meditation Trend Pulse", layout="wide")
inject_app_theme()

# ─────────────────────────────────────────────────────────────
# 📁 Data paths + last-updated stamp
# ─────────────────────────────────────────────────────────────
DATA_PATH = "../data/streamlit"
MAIN_DATA_FILE = os.path.join(DATA_PATH, "global_trend_summary.csv")
LAST_UPDATED_STR = last_updated_from_file(MAIN_DATA_FILE)

# Journaling path (ensure directory exists)
JOURNAL_PATH = "../data/journal_entries.txt"
os.makedirs(os.path.dirname(JOURNAL_PATH), exist_ok=True)

# ─────────────────────────────────────────────────────────────
# 🖼 Header
# ─────────────────────────────────────────────────────────────
page_header(
    "✨ Final Reflections",
    "A careful summary of the descriptive patterns in this Google Trends snapshot — "
    "followed by a moment to reflect on what these practices mean in your own life."
)

# ─────────────────────────────────────────────────────────────
# 🟩 Card 1 — What We Noticed (Heart)
# ─────────────────────────────────────────────────────────────
render_card(
    title_html=f"🔍 What We Noticed {soft_date_span(f'Since {LAST_UPDATED_STR}')}",
    body_html=(
        "📈 <strong>Breathwork</strong> ends the five-year window above its low starting score, producing a large start-to-end percentage change.<br/>"
        "🌍 Country results compare <strong>relative search interest</strong>; they do not measure audience size or overall demand.<br/>"
        "🔄 Related-query results highlight search associations across terms such as <em>anxiety</em> and <em>sleep</em>.<br/>"
        "⏳ These patterns are descriptive and should not be treated as evidence of individual motives or causation."
    ),
    color_hex=CHAKRA_ROOT,
    side="left",
    center=False
)

# ─────────────────────────────────────────────────────────────
# 🟨 Card 2 — Start Your Meditation Journey (Solar Plexus)
# ─────────────────────────────────────────────────────────────
render_card(
    title_html="🌱 Start Your Meditation Journey Today",
    body_html=(
        "Whether you're new or returning, let this be your sign. Take one deep breath. Feel the present moment.<br/>"
        "Even <strong>2 minutes of stillness</strong> can reshape your day."
    ),
    color_hex=CHAKRA_SACRAL,
    side="right",
    center=True
)


# ─────────────────────────────────────────────────────────────
# 🟥 Card 3 — Closing Quote (Root)
# ─────────────────────────────────────────────────────────────
render_card(
    title_html="💬 Closing Mantra",
    body_html='“The quieter you become, the more you can hear.” — Ram Dass',
    color_hex=CHAKRA_HEART,
    side="left",
    center=True
)

# ─────────────────────────────────────────────────────────────
# 🔗 Footer
# ─────────────────────────────────────────────────────────────
# Author / links card
render_home_author_card()
