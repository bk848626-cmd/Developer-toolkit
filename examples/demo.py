from tools.text_utils import (
    word_count,
    reverse_text,
    slugify,
    normalize_spaces
)

print("Word Count:", word_count("Hello developers"))
print("Reverse:", reverse_text("GitHub"))
print("Slug:", slugify("Developer Toolkit"))
print("Clean Text:", normalize_spaces("Hello   World"))
