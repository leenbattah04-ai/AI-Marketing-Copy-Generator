from config import SUPPORTED_PLATFORMS, SUPPORTED_TONES, PLATFORM_TEMPERATURE, PLATFORM_TOP_P
from prompt_builder import build_prompt

print("=================================")
print("  AI Marketing Copy Generator  ")
print("=================================\n")

# Get user inputs
product_name = input("Enter Product Name: ").strip()
description = input("Enter Product Description: ").strip()

# Get platform and validate
platform = input(f"Enter Platform {SUPPORTED_PLATFORMS}: ").strip()
platform = next((p for p in SUPPORTED_PLATFORMS if p.lower() == platform.lower()), None)
if platform is None:
    print(f" Not supported! Choose from {SUPPORTED_PLATFORMS}")
    exit()
# Get tone and validate
tone = input(f"Enter Tone {SUPPORTED_TONES}: ").strip().title()
if tone not in SUPPORTED_TONES:
    print(f" '{tone}' is not supported! Choose from {SUPPORTED_TONES}")
    exit()

# Print input summary
print("\n=================================")
print("         INPUT SUMMARY          ")
print("=================================")
print(f"Product  : {product_name}")
print(f"Platform : {platform}")
print(f"Tone     : {tone}")

from groq_client import generate_copy

# Build the prompt
prompt = build_prompt(product_name, description, platform, tone)
# Get parameters based on selected platform
temperature = PLATFORM_TEMPERATURE[platform]
top_p = PLATFORM_TOP_P[platform]

# Generate and print the copy
print("\n--- Generated Copy ---")
result = generate_copy(prompt, temperature, top_p)
print(result)
