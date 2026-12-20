"""Reusable fixed-baseline RGBA captions for MEI Reels (Pillow).
Run --self-test before using. This module does not align speech or render MP4.
"""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

CONFIG = Path(__file__).resolve().parents[1] / "docs" / "REELS_MEI_CONFIG.json"
FONTS = (
    "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
)

def settings(path=CONFIG):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data["legendas"], data["paleta"]

def load_font(config, path=None):
    # Reference used in the earlier approved caption style; do not silently
    # replace it with a font with different metrics.
    selected = Path(path) if path else next((Path(p) for p in FONTS if Path(p).is_file()), None)
    if selected is None or not selected.is_file():
        raise FileNotFoundError("Provide the approved sans-serif bold font path.")
    return ImageFont.truetype(str(selected), config["fonte_px"])

def ink(words, font, cfg, colors, highlight=()):
    if not words or any(not w or any(c.isspace() for c in w) for w in words):
        raise ValueError("Provide individual nonempty words.")
    if any(i < 0 or i >= len(words) for i in highlight):
        raise ValueError("Highlight index outside words.")
    # Keep the entire tile's vertical extent. All words use identical baseline.
    baseline = cfg["baseline_local_px"]
    stroke = cfg["contorno_texto_px"]
    margin = 16
    positions = []
    x = float(margin)
    for w in words:
        positions.append(round(x))
        x += font.getlength(w + " ")
    width = max(2*margin + 1, round(x)+margin)
    layer = Image.new("RGBA", (width, cfg["altura_fundo_px"]), (0,0,0,0))
    draw = ImageDraw.Draw(layer)
    for i, w in enumerate(words):
        bbox = draw.textbbox((positions[i], baseline), w, font=font, anchor="ls", stroke_width=stroke)
        if not (0 <= bbox[0] < bbox[2] <= width and 0 <= bbox[1] < bbox[3] <= layer.height):
            raise ValueError(f"Glyphs would be clipped: {w!r} {bbox!r}")
        draw.text((positions[i], baseline), w, font=font, anchor="ls",
                  fill=colors["destaque_ambar"] if i in highlight else colors["texto_claro"],
                  stroke_width=stroke, stroke_fill=cfg["contorno_texto"])
    box = layer.getbbox()
    if not box:
        raise ValueError("Empty text")
    # Crop ONLY along X. Never use crop(box) or recenter individual ink vertically.
    return layer.crop((box[0], 0, box[2], layer.height))

def split_caption(text, font, cfg, colors):
    """Return word lists in order. Assign each group its own real SRT interval."""
    words = text.split()
    groups, current = [], []
    limit = cfg["largura_max_texto_px"]
    for word in words:
        if ink([word],font,cfg,colors).width > limit:
            raise ValueError(f"Word too wide, review script: {word}")
        if current and ink(current+[word],font,cfg,colors).width > limit:
            groups.append(current)
            current = []
        current.append(word)
    if current:
        groups.append(current)
    assert [w for g in groups for w in g] == words
    return groups

def caption(words, font, cfg, colors, highlight=()):
    """Return (RGBA overlay, (x, y)). Composite into a 1080x1920 original frame."""
    painted = ink(words,font,cfg,colors,highlight)
    if painted.width > cfg["largura_max_texto_px"]:
        raise ValueError("Caption exceeds maximum width; split before rendering.")
    pad = cfg["padding_horizontal_total_px"]
    tile = Image.new("RGBA",(painted.width+pad,cfg["altura_fundo_px"]),(0,0,0,0))
    draw = ImageDraw.Draw(tile)
    draw.rounded_rectangle((1,2,tile.width-2,tile.height-2),
                           radius=cfg["raio_fundo_px"],fill=tuple(cfg["preenchimento_fundo_rgba"]))
    tile.alpha_composite(painted,(pad//2,0))
    pos = (cfg["centro_x_px"]-tile.width//2,cfg["centro_y_px"]-tile.height//2)
    assert pos[1] + cfg["baseline_local_px"] == cfg["baseline_global_px"]
    assert abs(pos[0]+tile.width/2-cfg["centro_x_px"]) <= 0.5
    return tile,pos

def self_test(cfg,colors,font):
    phrases = ["A visão empresarial", "capacitação, organizar", "direção estratégica.",
               "Onde você gostaria que", "MAIÚSCULAS ação", "gato e pêssego",
               "Quais são os valores da sua empresa neste momento?"]
    for phrase in phrases:
        groups = split_caption(phrase,font,cfg,colors)
        assert " ".join(" ".join(g) for g in groups) == phrase
        for group in groups:
            tile,pos = caption(group,font,cfg,colors,highlight=(0,))
            assert tile.height == cfg["altura_fundo_px"]
            assert tile.width <= cfg["largura_max_texto_px"]+cfg["padding_horizontal_total_px"]
            assert pos[1]+cfg["baseline_local_px"] == 1505
            # Actual ink must be invariant under color changes, including its y extent.
            a = ink(group,font,cfg,colors)
            b = ink(group,font,cfg,colors,highlight=(0,))
            assert a.size == b.size and a.getchannel("A").tobytes() == b.getchannel("A").tobytes()
    print("PASS: 7 phrases; complete text, fixed 1505px baseline, width, center and color-invariant glyph placement.")
    print("Visual and audio QA on the rendered video remain mandatory.")

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--config",type=Path,default=CONFIG)
    p.add_argument("--font",type=Path)
    args=p.parse_args()
    if not args.self_test:
        p.error("Use --self-test or import caption() into your video compositor.")
    cfg,colors=settings(args.config)
    self_test(cfg,colors,load_font(cfg,args.font))
