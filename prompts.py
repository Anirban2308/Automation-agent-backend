def generate_prompt(platform, product, audience, tone):
    return f"""
    Create a {tone} {platform} post for the following product.

    Product: {product}
    Target Audience: {audience}
    CTA: Try it now

    Keep it concise and engaging.
    """