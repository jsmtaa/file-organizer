import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host="localhost",
) as conn, conn.cursor() as cur:
    cur.execute("SELECT * FROM runs")
    print(cur.fetchall())


from pathlib import Path

import paths

folders = {
    "images": {
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp",
        ".svg", ".tiff", ".tif", ".ico", ".heic", ".avif",
    },
    "documents": {
        ".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".md",
        ".xls", ".xlsx", ".csv", ".ods", ".ppt", ".pptx", ".odp",
    },
    "videos": {
        ".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv",
        ".webm", ".m4v", ".mpg", ".mpeg", ".3gp",
    },
}

def organize():
    parent = paths.target_dir
    for child in parent.iterdir():
        if not child.is_file():
            continue
        suffix = '.' + str(child).split('.')[-1]
        flag = False
        for folder in folders:
            if suffix not in folders[folder]:
                continue
            else:
                flag = True
                Path(parent / folder).mkdir(exist_ok=True)
                print(child, "MOVE INTO", parent / folder)
                Path(child).move_into(parent / folder)
        if not flag:
            Path(parent / "other").mkdir(exist_ok=True)
            Path(child).move_into(parent / "other")
            print(child, "MOVE INTO test\\other")

organize()
