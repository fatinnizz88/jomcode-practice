# title = "Hello"
# views = 12.5
# published = True
# image_path = None
# print(type(title).__name__)
# print(title)
# print(type(views).__name__)
# print(type(published).__name__)
# print(type(image_path).__name__)

# example 2: Size and precedence
# size_bytes = 1_500_000
# size_mb = size_bytes / 1_000_000
# print(size_mb)
# print(2 + 3 * 4)
# print((2 + 3) * 4)
# print(23 // 5, 23 % 5)

# example 3: Clean and preview text
# title = " My Story "
# clean_title = title.strip()
# print(clean_title)
# print(clean_title[:5])
# print("Go"[:5])
# print(f"{clean_title}: {len(clean_title)} characters")

# example 4: Known-valid input conversion
# first = "12"
# second = "8"
# print(first + second)
# total = int(first) + int(second)
# print(total)
# print(f"{total} posts published")


#exercise1
title = "Go"
views_1 = 12
views_2 = 8
published = True
image_path = None
print(title.strip())
print(views_1 + views_2)
print(f"{views_1} and {views_2} total {views_1 + views_2}.")
print(f"Missing image is {image_path}")

# #exercise2
# email = "  ada@example.com  "
# title = " My Story "
# normalized_email = email.strip().lower()
# size_bytes = 2_500_000
# size_mb = size_bytes / 1_000_000
# print(f"Normalized email: {normalized_email}")
# print(f"Size in MB: {size_mb}")
# print(f"Title with preserved spacing: '{title}'")