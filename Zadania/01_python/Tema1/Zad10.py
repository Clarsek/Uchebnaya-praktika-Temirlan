for total in (98765, 3600, 59):
    hours = total // 3600
    minutes = total % 3600 // 60
    seconds = total % 60
    print(f"{total} с = {hours}:{minutes:02}:{seconds:02}")
