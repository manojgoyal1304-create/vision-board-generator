import os
from PIL import Image, ImageDraw

# 1. Create a pastel pink background canvas (width, height)
canvas_width = 1000
canvas_height = 1100
board = Image.new("RGBA", (canvas_width, canvas_height), "#FADADD")

# 2. Automatically grab the first 4 image files in this folder
valid_extensions = (".jpg", ".jpeg", ".png", ".webp")
photos = [
    f for f in sorted(os.listdir("."))
    if f.lower().endswith(valid_extensions) and f != "my_vision_board.png"
][:4]

# 3. Positions (x, y) and cute tilt angles for a 2x2 grid
positions = [(60, 60), (520, 60), (60, 520), (520, 520)]
angles = [-4, 5, 3, -5]

# 4. Loop through photos, add a white Polaroid border, tilt, and paste
for i in range(len(photos)):
    img = Image.open(photos[i]).convert("RGBA").resize((360, 360))
    
    polaroid = Image.new("RGBA", (400, 440), "white")
    polaroid.paste(img, (20, 20))
    
    tilted_polaroid = polaroid.rotate(angles[i], expand=True, resample=Image.BICUBIC)
    board.paste(tilted_polaroid, positions[i], tilted_polaroid)

# 5. Add a caption at the bottom
draw = ImageDraw.Draw(board)
draw.text((420, 1020), "2027 VISION BOARD", fill="#5C3A4D")

# 6. Save your final vision board!
board.convert("RGB").save("my_vision_board.png")
print("Done! Open my_vision_board.png in your folder to see it.")
