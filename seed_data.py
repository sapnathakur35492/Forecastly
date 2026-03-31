"""
Run this after migrations to populate all default data.
Usage: python manage.py shell < seed_data.py
"""
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from content.models import SiteSettings, TrustBadge, HowItWorks, Feature, UseCase, FAQ, PricingExample, NavLink
from pricing.models import PricingSettings, Region, Country

# ========== SITE SETTINGS ==========
SiteSettings.objects.get_or_create(pk=1)
print("✓ SiteSettings created")

# ========== PRICING SETTINGS ==========
PricingSettings.objects.get_or_create(pk=1)
print("✓ PricingSettings created")

# ========== TRUST BADGES ==========
badges = [
    ('🔬', 'Research-Backed', 'Primary + Secondary', 1),
    ('📐', 'Source-Validated', 'Cross-Verified Data', 2),
    ('🛡️', 'Analyst-Reviewed', 'Human QA Layer', 3),
    ('⏱️', '60-Min Delivery', 'Excel via Email', 4),
]
for icon, label, sub, order in badges:
    TrustBadge.objects.get_or_create(icon=icon, label=label, defaults={'sublabel': sub, 'display_order': order})
print(f"✓ {len(badges)} Trust Badges")

# ========== HOW IT WORKS ==========
steps = [
    (1, 'Describe your market', 'Enter any market or niche — our engine structures the scope and generates smart segmentation for you.', 1),
    (2, 'Preview & customize', 'Download a free demo Excel instantly to see the exact report structure. Then select your regions, countries, and data depth.', 2),
    (3, 'Analyst review & delivery', 'Our in-house analysts verify the segmentation and validate market numbers. Your Excel report lands in your inbox within 60 minutes.', 3),
]
for num, title, desc, order in steps:
    HowItWorks.objects.get_or_create(step_number=num, defaults={'title': title, 'description': desc, 'display_order': order})
print(f"✓ {len(steps)} How It Works steps")

# ========== FEATURES ==========
features = [
    ('📈', 'Global Market Sizing', 'TAM, CAGR, YoY with full 2025–2033 forecasts.', ['TAM', 'CAGR'], 1),
    ('🌍', 'Regional & Country Data', 'NA, Europe, APAC, LATAM, MEA + 50+ countries.', ['5 Regions', '50+ Countries'], 2),
    ('🔬', '3-Level Segmentation', 'Smart segmentation tailored to your market — auto-generated based on your report title with 3 layers of depth.', ['Granular', 'Intelligent'], 3),
    ('📊', 'Excel Delivery', 'Analyst-verified .xls workbook delivered to your inbox within 60 minutes of purchase.', ['.XLS', 'Analyst-Verified'], 4),
    ('📅', 'Flexible Forecasts', '5Y, 7Y, or full horizon to 2033.', ['5Y / 7Y / 10Y'], 5),
    ('💱', 'Multi-Currency', 'USD, EUR, GBP, JPY.', ['Revenue', 'Volume'], 6),
]
for icon, title, desc, tags, order in features:
    Feature.objects.get_or_create(title=title, defaults={'icon': icon, 'description': desc, 'tags': tags, 'display_order': order})
print(f"✓ {len(features)} Features")

# ========== USE CASES ==========
usecases = [
    ('🎯', 'Strategy Teams', 'Market entry, M&A, prioritization.', 1),
    ('💼', 'Consulting Firms', 'Client deliverables, due diligence.', 2),
    ('📊', 'Product Leaders', 'TAM/SAM for roadmaps.', 3),
    ('🏦', 'Investors & VCs', 'Market sizing for theses.', 4),
]
for icon, title, desc, order in usecases:
    UseCase.objects.get_or_create(title=title, defaults={'icon': icon, 'description': desc, 'display_order': order})
print(f"✓ {len(usecases)} Use Cases")

# ========== FAQ ==========
faqs = [
    ('Can I see the report structure before paying?', 'Absolutely — and you do not need to pay anything. You can download a free demo Excel instantly for any market and any package configuration. The demo contains the exact same structure, formatting, sheets, and segmentation as the paid version — just with placeholder "xx.xx" values instead of real data.', 1),
    ('What will I receive after purchase?', 'Within 60 minutes of payment, you will receive a professionally structured .xls Excel file delivered to your registered email. Before delivery, our in-house analysts review the segmentation and validate the market numbers to ensure accuracy.', 2),
    ('Why does delivery take 60 minutes?', 'Unlike auto-generated reports, every Forecastly.io report goes through a human review layer. Our in-house research analysts reconfirm the segmentation structure, cross-check data sources, and validate the market numbers before the file reaches you.', 3),
    ('Which countries are included?', 'Every report includes 17 countries across 5 regions: US, Canada (North America), Germany, UK, France, Rest of Europe (Europe), China, Japan, India, South Korea, Rest of Asia-Pacific (APAC), Saudi Arabia, South Africa, Rest of MEA (Middle East & Africa), Brazil, Mexico, Rest of Latin America (LATAM).', 4),
    ('What payment methods do you accept?', 'We accept payments through Stripe (all major credit and debit cards, Apple Pay, Google Pay) and PayPal. All transactions are secure and encrypted.', 5),
    ('What if I have questions about the data?', 'We stand behind every report. If you have questions about any numbers, methodology, or data points, simply email us with your report ID. Our research team will respond with clarifications at no extra cost.', 6),
    ('How is the market segmentation generated?', 'Our engine analyzes your report title and generates 3 levels of segmentation tailored to that specific market. Before delivery, our analysts verify that the segmentation is appropriate and accurate.', 7),
    ('What is the difference between packages?', 'There are no fixed packages. You build your own report — select Global ($20), add any countries ($20 each), and optionally turn on 3-level segmentation (+$99 flat). If you select 10+ countries, the price auto-caps at $199. With segmentation, it caps at $299.', 8),
]
for q, a, order in faqs:
    FAQ.objects.get_or_create(question=q, defaults={'answer': a, 'display_order': order})
print(f"✓ {len(faqs)} FAQs")

# ========== PRICING EXAMPLES ==========
examples = [
    ('Only US market data', '$20', '1 country × $20', 1),
    ('Global + US + segments', '$139', '$20 + $20 + $99', 2),
    ('North America (2 countries)', '$40', '2 countries × $20', 3),
    ('All 17 countries', '$199', '$340 → auto-capped', 4),
    ('5 countries + segments', '$199', '$100 + $99', 5),
    ('All countries + segments', '$299', '$199 + $99 → capped', 6),
]
for scenario, price, calc, order in examples:
    PricingExample.objects.get_or_create(scenario=scenario, defaults={'price': price, 'calculation': calc, 'display_order': order})
print(f"✓ {len(examples)} Pricing Examples")

# ========== NAV LINKS ==========
navs = [
    ('How It Works', 'how-sec', '', False, 1),
    ('What You Get', 'feat-sec', '', False, 2),
    ('Pricing', 'price-sec', '', False, 3),
    ('FAQ', 'faq-sec', '', False, 4),
    ('Blog', '', '#', False, 5),
    ('Get Started', '', '', True, 6),
]
for label, scroll, url, cta, order in navs:
    NavLink.objects.get_or_create(label=label, defaults={'scroll_target': scroll, 'url': url, 'is_cta': cta, 'display_order': order})
print(f"✓ {len(navs)} Nav Links")

# ========== REGIONS & COUNTRIES ==========
region_data = [
    ('North America', 'north-america', 1, [
        ('US', False, 1),
        ('Canada', False, 2),
    ]),
    ('Europe', 'europe', 2, [
        ('Germany', False, 1),
        ('UK', False, 2),
        ('France', False, 3),
        ('Rest of Europe', True, 4),
    ]),
    ('Asia-Pacific', 'asia-pacific', 3, [
        ('China', False, 1),
        ('Japan', False, 2),
        ('India', False, 3),
        ('South Korea', False, 4),
        ('Rest of Asia-Pacific', True, 5),
    ]),
    ('Middle East and Africa', 'middle-east-and-africa', 4, [
        ('Saudi Arabia', False, 1),
        ('South Africa', False, 2),
        ('Rest of Middle East and Africa', True, 3),
    ]),
    ('Latin America', 'latin-america', 5, [
        ('Brazil', False, 1),
        ('Mexico', False, 2),
        ('Rest of Latin America', True, 3),
    ]),
]
for rname, rslug, rorder, countries in region_data:
    region, _ = Region.objects.get_or_create(slug=rslug, defaults={'name': rname, 'display_order': rorder})
    for cname, is_rest, corder in countries:
        Country.objects.get_or_create(
            name=cname, region=region,
            defaults={'is_rest_of': is_rest, 'display_order': corder}
        )
print(f"✓ 5 Regions, 17 Countries seeded")

print("\n🎉 All seed data populated successfully!")
