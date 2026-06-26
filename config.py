# المنصات المدعومة
SUPPORTED_PLATFORMS = ["LinkedIn", "Instagram", "Email"]

# الأساليب المدعومة
SUPPORTED_TONES = ["Professional", "Witty", "Formal", "Casual"]

# القيود الخاصة بكل منصة
PLATFORM_CONSTRAINTS = {
    "LinkedIn": "Maximum 3000 characters, professional audience",
    "Instagram": "Maximum 2200 characters, casual and visual audience, use emojis and hashtags",
    "Email": "Maximum 500 words, clear subject line, formal structure",
}
# Temperature settings per platform
PLATFORM_TEMPERATURE = {
    "LinkedIn":  0.7,
    "Instagram": 1.0,
    "Email":     0.2,
}
# Top_P settings per platform
PLATFORM_TOP_P = {
    "LinkedIn":  0.8,
    "Instagram": 0.95,
    "Email":     0.5,
  
}