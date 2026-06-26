from config import PLATFORM_CONSTRAINTS

def build_prompt(product_name, description, platform, tone):
    
    # Get the constraints for the selected platform
    constraints = PLATFORM_CONSTRAINTS[platform]
    
    # Build the prompt using f-string
    prompt = f"""
You are a professional marketing copywriter.

Write a {tone} marketing post for the following product:
- Product Name: {product_name}
- Description: {description}
- Platform: {platform}
- Constraints: {constraints}

Write only the final copy, no explanations.
"""
    return prompt