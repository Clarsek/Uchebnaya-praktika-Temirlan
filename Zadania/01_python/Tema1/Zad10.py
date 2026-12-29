for i in (98765, 3600, 59):
    h = i // 3600
    m = i % 3600 // 60
    s = i % 60
    print(f"{i} seconds = {h} hours: {m} minut: {s} seconds")
