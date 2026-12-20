from pathlib import Path

folder=Path(__file__).resolve().parents[2] / "data" / "runbooks"


def split_into_chunks(text):
    split_text = text.split("\n## ")
    title=split_text[0].replace("#","").strip()

    chunks=[]
    for part in split_text[1:]:
        heading,content=part.split("\n",1)
        chunks.append({
            "title":title,
            "heading":heading.strip(),
            "content":content.strip()
        })
    return chunks



for file in folder.glob("*.md"):
    text=file.read_text(encoding="utf8")
    for chunk in split_into_chunks(text):
        print(chunk)
        print("---")
        
