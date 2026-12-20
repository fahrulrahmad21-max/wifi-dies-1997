LINE = "When the Wi-Fi dies I restart the router, then my laptop, then my life choices, before remembering I own books and briefly becoming a person from 1997."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
