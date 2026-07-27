# FinFacts - Rule-Based Financial Headline Fact Extractor

import re

import pandas as pd
import streamlit as st
import feedparser

from resources import (
    TICKERS, METRICS, INVERSE_METRICS,
    UP_WORDS, DOWN_WORDS, FLAT_WORDS, MONTHS,
)


# EXTRACTION ENGINE

def normalize(text):
    t = text.lower()
    t = re.sub(r"[‘’]", "'", t)
    t = re.sub(r"(?<=\d),(?=\d)", "", t)          
    t = re.sub(r"[-–—/]", " ", t)
    t = re.sub(r"[^\w\s%₹.]", " ", t)             
    return re.sub(r"\s+", " ", t).strip()


def _best_match(text, table):
    best = None
    for key, value in table.items():
        m = re.search(r"\b" + re.escape(key) + r"\b", text)
        if m:
            rank = (m.start(), -len(key))
            if best is None or rank < best[0]:
                best = (rank, value)
    return best[1] if best else None


def find_company(text):
    return _best_match(text, TICKERS)


_RESULTS_LEAD = re.compile(r"^([A-Za-z][A-Za-z&.\- ]{1,34}?)\s+Q[1-4]\b")


def find_company_name(headline):
    m = _RESULTS_LEAD.match(headline.strip())
    if not m:
        return None
    name = m.group(1).strip()
    return name if len(name.split()) <= 4 else None


def find_metric(text):
    return _best_match(text, METRICS)


def find_direction(text):
    words = text.split()
    for i, word in enumerate(words):
        if word in ("up", "down") and words[i + 1:i + 2] == ["to"]:
            continue
        if word in UP_WORDS:
            return "UP", word
        if word in DOWN_WORDS:
            return "DOWN", word
        if word in FLAT_WORDS:
            return "FLAT", word
    return None, None


def find_magnitude(text):
    units = {"cr": "crore", "bn": "billion", "mn": "million"}
    found = []

    for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(?:%|per cent|percent)", text):
        found.append((m.start(), f"{m.group(1)}%"))

    for m in re.finditer(r"(\d+)\s*(?:bps|basis points)", text):
        found.append((m.start(), f"{m.group(1)} bps"))

    for m in re.finditer(
        r"(?:₹|rs\.?)\s*(\d+(?:\.\d+)?)\s*(crore|cr|lakh|billion|bn|million|mn)\b",
        text,
    ):
        found.append((m.start(), f"₹{m.group(1)} {units.get(m.group(2), m.group(2))}"))

    for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(?:x|times|fold)\b", text):
        found.append((m.start(), f"{m.group(1)}x"))

    return min(found)[1] if found else None


def find_period(text):
    parts = []
    for pattern, fmt in (
        (r"\bq([1-4])\b", "Q{}"),
        (r"\bh([12])\b", "H{}"),
        (r"\bfy\s?(\d{2,4})\b", "FY{}"),
    ):
        m = re.search(pattern, text)
        if m:
            parts.append(fmt.format(m.group(1)))

    m = re.search(rf"\b({MONTHS})\s+quarter\b", text)
    if m:
        parts.append(f"{m.group(1).capitalize()} quarter")

    for pattern, label in (
        (r"\b(yoy|y o y|year on year)\b", "YoY"),
        (r"\b(qoq|q o q|quarter on quarter)\b", "QoQ"),
        (r"\b(mom|m o m|month on month)\b", "MoM"),
    ):
        if re.search(pattern, text):
            parts.append(label)
            break

    return " ".join(parts) if parts else None


def derive_signal(direction, metric):
    if direction is None or direction == "FLAT":
        return "NEUTRAL"
    bullish = direction == "UP"
    if metric in INVERSE_METRICS:
        bullish = not bullish
    return "BULLISH" if bullish else "BEARISH"


def extract_facts(headline):
    text = normalize(headline)
    company = find_company(text) or find_company_name(headline)
    metric = find_metric(text)
    direction, _ = find_direction(text)
    magnitude = find_magnitude(text)

    if direction is None or (company is None and metric is None):
        return None

    return {
        "Company": company or "—",
        "Metric": metric or "—",
        "Direction": direction,
        "Magnitude": magnitude or "—",
        "Period": find_period(text) or "—",
        "Signal": derive_signal(direction, metric),
        "Headline": headline,
    }


# LIVE NEWS FEED

RSS_FEEDS = [
    "https://economictimes.indiatimes.com/markets/stocks/rssfeeds/2146842.cms",
    "https://www.moneycontrol.com/rss/buzzingstocks.xml",
    "https://www.business-standard.com/rss/markets-106.rss",
]


@st.cache_data(ttl=120, show_spinner=False)
def fetch_live_headlines(limit=30):
    out = []
    for url in RSS_FEEDS:
        try:
            for entry in feedparser.parse(url).entries[:limit]:
                title = (entry.get("title") or "").strip()
                if title and title not in out:
                    out.append(title)
        except Exception:
            continue
    return out


# STREAMLIT UI

def main():
    st.set_page_config(page_title="FinFacts", page_icon="📈")
    st.title("📈 FinFacts")
    st.caption(
        "Extraction of structured facts from market headlines."
    )

    source = st.radio(
        "Headline source", ["Live news feed", "Paste headlines"], horizontal=True
    )

    if source == "Live news feed":
        if st.button("🔄 Refresh feed"):
            fetch_live_headlines.clear()
        headlines = fetch_live_headlines()
        st.caption(
            f"{len(headlines)} headlines pulled from live RSS"
            if headlines else "Feeds unreachable — check your connection."
        )
    else:
        raw = st.text_area(
            "One headline per line",
            height=200,
            placeholder="Infosys Q3 net profit up 23% YoY",
        )
        headlines = [ln.strip() for ln in raw.splitlines() if ln.strip()]

    facts = [f for f in (extract_facts(h) for h in headlines) if f]
    if not facts:
        st.info(
            "No facts extracted. A headline needs a direction word "
            "(*rises, falls, narrows…*) plus a company or a metric."
        )
        return

    df = pd.DataFrame(facts)
    bull = int((df["Signal"] == "BULLISH").sum())
    bear = int((df["Signal"] == "BEARISH").sum())
    st.markdown(
        f"**{len(headlines)}** headlines → **{len(facts)}** facts "
        f"({len(facts) / len(headlines):.0%} coverage) · "
        f":green[{bull} bullish] · :red[{bear} bearish]"
    )

    st.dataframe(df, use_container_width=True, hide_index=True)


main()