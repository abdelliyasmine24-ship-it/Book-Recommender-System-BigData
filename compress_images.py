
from PIL import Image
from pathlib import Path

folders = [
    Path("output/screenshots"),
    Path("output/figures")
]

for folder in folders:
    if not folder.exists():
        print("Folder not found:", folder)
        continue

    for path in folder.glob("*.png"):
        try:
            with Image.open(path) as img:
                img = img.convert("RGB")
                img.thumbnail((1400, 1400))

                output_path = path.with_suffix(".jpg")
                img.save(
                    output_path,
                    "JPEG",
                    quality=72,
                    optimize=True
                )

            print("Compressed:", path.name, "->", output_path.name)

        except Exception as e:
            print("Error:", path.name, e)

print("Compression finished.")
