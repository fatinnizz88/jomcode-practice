# # example 1: Title length rules
# title =  " Hello ".strip()
# print(len(title))
# valid = 1 <= len(title) <= 160
# if valid:
#     print("Ready")
# else:
#     print("Check title")
    
# #example 2: Choose one status
# views = 250
# if views == 0:
#     label = "New"
# elif views < 100:
#     label = "Growing"
# else:
#     label = "Popular"
# print(label)

#example 3: Ownership decision
# signed_in = True
# user_id = "user-a"
# author_id = "user-b"
# can_edit = signed_in and user_id == author_id
# print(can_edit)
# print(not signed_in)

# example 4: Missing and empty values
# image_path = "Go.png"
# if image_path is None:
#     print("No image")
# title = ""
# if not title:
#     print("Blank title")
# print(image_path == title)

#task1
# Allow publishing only when signed in and a trimmed title has 1 to 160 characters. Signed out fails. Whitespace title fails. " Hello " succeeds when signed in.
published = False
signed_in = True
title = " Hello ".strip()
can_publish = signed_in and 1 <= len(title) <= 160
    
    
#task2
# Classify an upload as missing, acceptable or too large. Limit it to 5 MiB. None is missing. Exactly 5 MiB is acceptable. One byte more is too large.
max_size = 5 * 1024 * 1024
upload_size = 4 * 1024 * 1024 + 1
if upload_size is None:
    print("Missing")
elif upload_size <= max_size:
    print("Acceptable")
else:
    print("Too large")    