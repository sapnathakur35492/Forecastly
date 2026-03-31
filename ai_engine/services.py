import os
import re
import hashlib
from openai import OpenAI
from django.core.cache import cache

CACHE_TTL = 60 * 60 * 24  # 24 hours


def generate_market_segmentation(market_name):
    """Call OpenAI to generate market segmentation. Uses cache for repeated queries."""
    cache_key = 'seg_' + hashlib.md5(market_name.lower().strip().encode()).hexdigest()
    cached = cache.get(cache_key)
    if cached:
        return cached

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    prompt = f"""You are a professional market research analyst. When a user provides a market or product/service query, you will generate a structured market segmentation report by following these steps internally:
1. Analyze the commercial viability of the product or service in question — consider demand, growth potential, monetization, and real-world adoption.
2. Research and study the top 10 competitors active in that market space, and identify their commercially viable products or services related to the queried market.
3. Based on this analysis, generate a market segmentation with a maximum of 3 segments. If fewer than 3 meaningful segments exist for the market, include only what is relevant. For each segment, include only the number of sub-segments that are genuinely relevant to that market — this can range from 2 to a maximum of 5 meaningful sub-segments. Do not pad or force sub-segments to reach any fixed count. The last sub-segment of every segment must always be "Others", which counts toward the maximum. So the total sub-segments per segment (including "Others") can range from 3 to 6, strictly driven by market relevance.
Rules:
- NEVER include "Geography", "Region", "By Geography", "By Region", or any geography/location-based segment. Geography is already handled separately by country selection in the platform. All segments must be product/market/industry characteristics only (e.g., By Type, By Application, By End-User, By Material, By Component, By Technology, etc.).
- Do not reference or mention any third-party market research providers (e.g., Gartner, IDC, Statista, Grand View Research, etc.)
- Do not include any preamble, explanation, methodology notes, or commentary before or after the segmentation output.
- Output only the structured segmentation in the exact format specified below.
- Sub-segment count per segment must not exceed 6 (including "Others").
Output format (strict):
Segment 1: [Segment Name]
- [Sub-segment 1]
- [Sub-segment 2]
- [Sub-segment 3]
- [Sub-segment 4]
- [Sub-segment 5]
- Others

Segment 2: [Segment Name]
- [Sub-segment 1]
- [Sub-segment 2]
- [Sub-segment 3]
- [Sub-segment 4]
- [Sub-segment 5]
- Others

(Repeat for Segment 3 if applicable)

Market Query: {market_name}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a professional market researcher."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
        )
        raw = response.choices[0].message.content.strip()
        cache.set(cache_key, raw, CACHE_TTL)
        return raw
    except Exception as e:
        return str(e)


def parse_segmentation_response(text):
    """Parse the raw AI text into structured segments."""
    segments = []
    current_segment = None

    for line in text.split('\n'):
        line = line.strip()
        if not line:
            continue

        if line.lower().startswith('segment '):
            parts = line.split(':', 1)
            name = parts[1].strip() if len(parts) > 1 else line
            name = name.strip('[]* ')
            current_segment = {"name": name, "subsegments": []}
            segments.append(current_segment)
        elif line.startswith('-'):
            if current_segment is not None:
                sub = line[1:].strip().strip('[]* ')
                if sub:
                    current_segment["subsegments"].append(sub)

    if not segments:
        segments = [
            {"name": "By Type", "subsegments": ["Hardware", "Software", "Services", "Others"]},
            {"name": "By Application", "subsegments": ["Residential", "Commercial", "Industrial", "Others"]}
        ]

    return {"segments": segments}


def validate_segmentation(parsed_data):
    """
    Enforce validation rules on parsed segmentation:
    - Max 3 segments
    - Max 6 subsegments per segment (including "Others")
    - "Others" must always be the last subsegment
    Returns validated data. Never returns invalid structure.
    """
    segments = parsed_data.get("segments", [])

    # Rule 0: Filter out geography/region segments (geography is handled by country selection)
    geo_keywords = ['geography', 'region', 'by geography', 'by region', 'geographic',
                    'by country', 'by location', 'location', 'regional']
    segments = [s for s in segments if not any(
        kw in s.get('name', '').lower() for kw in geo_keywords
    )]

    # Rule 1: Max 3 segments
    if len(segments) > 3:
        segments = segments[:3]

    validated_segments = []
    for seg in segments:
        name = seg.get("name", "Segment")
        subs = seg.get("subsegments", [])

        # Remove any existing "Others" entries (case-insensitive)
        clean_subs = [s for s in subs if s.lower().strip() != "others"]

        # Rule 2: Max 5 non-Others subsegments (so total including Others = 6)
        if len(clean_subs) > 5:
            clean_subs = clean_subs[:5]

        # Rule 3: Always append "Others" as the last subsegment
        clean_subs.append("Others")

        validated_segments.append({
            "name": name,
            "subsegments": clean_subs
        })

    if not validated_segments:
        validated_segments = [
            {"name": "By Type", "subsegments": ["Hardware", "Software", "Services", "Others"]},
            {"name": "By Application", "subsegments": ["Residential", "Commercial", "Industrial", "Others"]}
        ]

    return {"segments": validated_segments}
