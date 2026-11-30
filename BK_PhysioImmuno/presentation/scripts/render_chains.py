#!/usr/bin/env python3
"""
Renders the presentation's chain figures as PNGs.

Why a script and not Slides shapes: the Slides API cannot measure text. A tile
built at a fixed height clips its label, a connector label placed beside a
vertical arrow lands on the tile below, and the figure drifts as text is
edited. Here every line is measured in the font it is drawn in, each box height
is made from the measured lines, and the chain is fitted to the canvas by
scaling all sizes by one factor. Nothing rendered can overflow.

Run:
    ~/Documents/mcp-tools/google_slides_toolkit/.venv/bin/python render_chains.py
    ~/Documents/mcp-tools/google_slides_toolkit/.venv/bin/python render_chains.py m1_uv_chain

Figures go to ../figures/<name>.png at 300 dpi, so a figure placed at its
design size in points lands at the intended size on the slide and prints sharp.
"""

import os
import sys

from matplotlib import font_manager, textpath
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrow, FancyBboxPatch

FIGURE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")

INK = "#0B1C33"
MUTED = "#5B6C80"
ACCENT = "#E86D3C"
BORDER = "#D5E1F0"
HIGHLIGHT = "#F2F7FD"
FONT = "DejaVu Sans"

#: Connector arrow geometry, in multiples of the connector font size (points).
#: The gap used to be sized from the connector label text only, so the head was
#: longer than the shaft it sits on and the arrow rendered as a blob with a stub.
#: The gap is sized from head + shaft + clearance at both ends, the shaft minimum
#: is the long term so the arrow reads as a long arrow, and the head is capped at
#: 30% of the drawn length so it can never crowd out the shaft.
#: The head is drawn as a triangle whose width is HEAD_WIDTH_FACTOR times its length:
#: matplotlib's `-|>` head is drawn at a fixed aspect, so a capped head came out
#: narrow and squeezed. A wide triangle is drawn here instead, so widening the head
#: is one number and the shaft keeps its width.
HEAD_FACTOR = 0.5
SHAFT_MIN_FACTOR = 1.6
END_CLEARANCE = 2.0
MAX_HEAD_RATIO = 0.3
SHAFT_WEIGHT = 2.2
HEAD_WIDTH_FACTOR = 2.2


def text_width(text, size, bold=False):
    """Text width in points, measured with the font that is drawn."""
    if not text:
        return 0.0
    prop = font_manager.FontProperties(family=FONT, weight="bold" if bold else "normal")
    return textpath.TextPath((0, 0), text, size=size, prop=prop).get_extents().width


def wrap(text, size, max_width, bold=False):
    """Greedy word wrap at measured width, so a line never overflows its box."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else f"{current} {word}"
        if text_width(trial, size, bold) <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def plan_chain(nodes, canvas_w, canvas_h, label_size=14.0, sub_size=10.0, conn_size=11.0,
              box_w=250.0, gap=24.0, pad=10.0, pad_top_factor=1.2, pad_bottom_factor=2.4,
              block_gap=2.0):
    """
    Plans a top-to-bottom chain inside canvas_w x canvas_h points.

    `nodes` is `[{"label": ..., "sub": ..., "then": ...}]`; `then` is the label
    on the connector after that node. The last node is highlighted, unless one
    node carries `"accent": True`, which marks the tile the slide is about.
    The gap is sized from the connector label band and the arrow geometry
    (head + shaft + clearance), so a connector label and its arrow always fit
    between two tiles; then the chain is fitted to the canvas height by scaling
    label, sub, pad and font sizes by one factor.

    Padding is asymmetric (`pad_top_factor` / `pad_bottom_factor`): centring the
    text block leaves the small sub text sitting on the bottom border, so the
    bottom padding is set from the sub text's need for clearance, not from the
    label's.
    """
    conn_h = max([conn_size * 1.2 * len(wrap(n.get("then", ""), conn_size, 110, bold=True))
                  for n in nodes], default=0)
    # The arrow clearance is paid only where an arrow is drawn. A panel whose tiles
    # carry no connector (parallel measurements, not a sequence) gets the named gap,
    # so it does not shrink its text to pay for four arrows that are never drawn.
    has_connector = any(n.get("then") for n in nodes[:-1])
    arrow_need = conn_size * (HEAD_FACTOR + SHAFT_MIN_FACTOR) + 2 * END_CLEARANCE if has_connector else 0.0
    gap = max(gap, conn_h + 4, arrow_need)

    fit_to = canvas_h - 6
    scale = 1.0
    for _ in range(60):
        ls, ss, pd = label_size * scale, sub_size * scale, pad * scale
        box_h = [pd * pad_top_factor + len(wrap(n.get("label", ""), ls, box_w - 2 * pd, True)) * ls * 1.2
                  + block_gap + len(wrap(n.get("sub", ""), ss, box_w - 2 * pd)) * ss * 1.2
                  + pd * pad_bottom_factor for n in nodes]
        total = sum(box_h) + gap * (len(nodes) - 1)
        if total <= fit_to:
            break
        scale *= fit_to / total

    ls, ss, pd = label_size * scale, sub_size * scale, pad * scale
    pad_top, pad_bottom = pd * pad_top_factor, pd * pad_bottom_factor
    box_h = [pad_top + len(wrap(n.get("label", ""), ls, box_w - 2 * pd, True)) * ls * 1.2
             + block_gap + len(wrap(n.get("sub", ""), ss, box_w - 2 * pd)) * ss * 1.2
             + pad_bottom for n in nodes]
    total = sum(box_h) + gap * (len(nodes) - 1)
    centre = canvas_w / 2
    y = max(0.0, (canvas_h - total) / 2)

    boxes, arrows, labels = [], [], []
    for i, node in enumerate(nodes):
        label_lines = wrap(node.get("label", ""), ls, box_w - 2 * pd, True)
        sub_lines = wrap(node.get("sub", ""), ss, box_w - 2 * pd)
        boxes.append({
            "x": centre - box_w / 2, "y": y, "w": box_w, "h": box_h[i],
            "label_lines": label_lines, "sub_lines": sub_lines,
            "label_size": ls, "sub_size": ss, "pad_top": pad_top, "pad_bottom": pad_bottom,
            "block_gap": block_gap,
            "accent": node.get("accent") if any(n.get("accent") for n in nodes) else i == len(nodes) - 1,
        })
        connector = node.get("then")
        if connector and i < len(nodes) - 1:
            top, bottom = y + box_h[i] + END_CLEARANCE, y + box_h[i] + gap - END_CLEARANCE
            arrows.append({"x": centre, "y1": top, "y2": bottom,
                           "size": conn_size * scale, "head": conn_size * scale * HEAD_FACTOR})
            lines = wrap(connector, conn_size * scale, 110, True)
            band = len(lines) * conn_size * scale * 1.2
            labels.append({"x": centre + 12, "y": (top + bottom) / 2 - band / 2 + conn_size * scale * 0.6,
                           "lines": lines, "size": conn_size * scale})
        y += box_h[i] + gap
    return {"canvas_w": canvas_w, "canvas_h": canvas_h, "gap": gap,
            "boxes": boxes, "arrows": arrows, "labels": labels}


def draw(plan, out_path, dpi=300):
    """
    Renders a plan to PNG. Slide coordinates are used, y growing downward.

    The axes are made to fill the whole figure. With the default subplot margins
    (left 0.1, right 0.9, bottom 0.1, top 0.9) the axes box is 80% of the image,
    so `set_aspect("equal")` drew the canvas at 80% of its design points: a 300 pt
    tile rendered as 240 pt, every font landed at 80% of its planned pt, and the
    trimmed PNG reported a size 1.25x smaller than the figure the plan describes.
    Removing the margins makes one canvas point one rendered point, so the
    measured text widths and the drawn widths are the same scale.
    """
    w, h = plan["canvas_w"], plan["canvas_h"]
    fig = plt.figure(figsize=(w / 72, h / 72), dpi=dpi)
    ax = fig.add_subplot(111)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    ax.set_xlim(0, w)
    ax.set_ylim(h, 0)
    ax.set_axis_off()
    ax.set_aspect("equal")

    for box in plan["boxes"]:
        fill, edge = (HIGHLIGHT, ACCENT) if box["accent"] else ("#FFFFFF", BORDER)
        x, y, bw, bh = box["x"], box["y"], box["w"], box["h"]
        ax.add_patch(FancyBboxPatch((x, y), bw, bh, boxstyle="round,pad=0,rounding_size=8",
                                   facecolor=fill, edgecolor=edge, linewidth=1.6))
        # Text is drawn at the centre of each measured line box, so the block
        # model (pad_top, label band, block_gap, sub band, pad_bottom) is the
        # same space the drawing uses and the sub text always clears the border.
        label_h = len(box["label_lines"]) * box["label_size"] * 1.2
        sub_h = len(box["sub_lines"]) * box["sub_size"] * 1.2
        label_top = y + box["pad_top"]
        sub_top = label_top + label_h + box["block_gap"]
        for k, line in enumerate(box["label_lines"]):
            ax.text(x + bw / 2, label_top + (k + 0.5) * box["label_size"] * 1.2, line,
                    ha="center", va="center", fontsize=box["label_size"], fontweight="bold", color=INK)
        for k, line in enumerate(box["sub_lines"]):
            ax.text(x + bw / 2, sub_top + (k + 0.5) * box["sub_size"] * 1.2, line,
                    ha="center", va="center", fontsize=box["sub_size"], color=MUTED)

    for arrow in plan["arrows"]:
        # Head size is set in points, not through a fixed-aspect arrow style: the head
        # is capped at 30% of the arrow's length and drawn HEAD_WIDTH_FACTOR times as
        # wide as it is long, so widening the head is one number.
        length = arrow["y2"] - arrow["y1"]
        head_len = min(arrow["head"], length * MAX_HEAD_RATIO)
        head_w = head_len * HEAD_WIDTH_FACTOR
        ax.add_patch(FancyArrow(arrow["x"], arrow["y1"], 0, length,
                                width=SHAFT_WEIGHT, head_width=head_w, head_length=head_len,
                                length_includes_head=True,
                                facecolor=ACCENT, edgecolor=ACCENT, linewidth=SHAFT_WEIGHT))

    for label in plan["labels"]:
        for k, line in enumerate(label["lines"]):
            ax.text(label["x"], label["y"] + k * label["size"] * 1.2, line,
                    ha="left", va="center", fontsize=label["size"], fontweight="bold", color=ACCENT)

    fig.savefig(out_path, dpi=dpi, facecolor="white")
    plt.close(fig)
    return out_path


def trim(out_path, dpi=300, pad_px=12):
    """
    Crops the white margin around the drawn figure.

    The canvas is centred, so a figure rendered on a 350x250 pt canvas carries
    tens of points of empty margin on every side. Trimming leaves only the pixels
    that are drawn, so the PNG dropped on a slide shows the figure and not the
    margin, and the size given to it in Slides is the size of the figure.
    `pad_px` keeps clearance at 300 dpi so a rounded tile border is never cut.
    Returns the trimmed size in pixels.
    """
    from PIL import Image, ImageChops

    im = Image.open(out_path)
    bbox = ImageChops.invert(im.convert("L")).getbbox()
    if bbox is None:
        return im.size
    left, top, right, bottom = bbox
    box = (max(0, left - pad_px), max(0, top - pad_px),
           min(im.width, right + pad_px), min(im.height, bottom + pad_px))
    cropped = im.crop(box)
    cropped.save(out_path, dpi=(dpi, dpi))
    return cropped.size


def trimmed_pt(size, dpi=300):
    """Pixel size as the points it lands at when placed at 300 dpi."""
    return tuple(round(s * 72 / dpi) for s in size)


FIGURES = {
    # Slide 7, Mechanism 1: the course's UV chain, ending in the visible sign.
    "m1_uv_chain": {
        "canvas": (350, 250),
        # The column gives 350x250 pt and five tiles must fit in it, so the
        # sizes below are the target sizes: the fit loop scales them together
        # if the measured chain runs over. Connector labels are one word, so
        # the gap only needs the arrow plus one line.
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        # Each connector names what the step above does to the step below.
        "nodes": [
            {"label": "Ultraviolet light", "sub": "penetrates into the living dermis", "then": "generates"},
            {"label": "ROS (free radicals)", "sub": "accumulate as the skin ages", "then": "activates"},
            {"label": "AP-1", "sub": "stress signal, switches on MMP", "then": "turns on"},
            {"label": "MMP enzymes", "sub": "cut collagen & elastin", "then": "cuts"},
            {"label": "Fragmented collagen", "sub": "the dermis loses its support"},
        ],
    },
    # Slide 8, Mechanism 2: the aged dermis instructs the epidermis.
    # Same canvas and sizes as M1 so the two chain slides sit at the same size.
    "m2_il17_chain": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "Aged dermis", "sub": "T helper, γδ T and innate lymphoid cells shift to IL-17", "then": "releases"},
            {"label": "IL-17", "sub": "the signal made in the dermis", "then": "activates"},
            {"label": "NF-κB", "sub": "the inflammation switch in epidermal cells", "then": "keeps on"},
            {"label": "Chronic inflammation", "sub": "the visible sign in aged skin"},
        ],
    },
    # Slide 9, what was measured: the four outcomes of the IL-17 blockade.
    # No `then` keys, so plan_chain draws no arrows: the tiles are parallel
    # measurements, not a sequence, and the gap between them reads as separation.
    # The last tile is highlighted, which is the slide's convention for the
    # outcome you can see on the face.
    "m2_il17_measured": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "IL-17 blockade in aged mice", "sub": "antibody given systemically"},
            {"label": "Pro-inflammatory state", "sub": "lowered"},
            {"label": "Epidermis thickness", "sub": "increased"},
            {"label": "Cornified layer", "sub": "thinned"},
            {"label": "Follicle regrowth", "sub": "improved"},
        ],
    },
    # Slide 10, where the claim stops: the four limits of the same experiment.
    "m2_il17_limits": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "Aged mice, not human skin", "sub": "no human measurement"},
            {"label": "Blockade given systemically", "sub": "not applied to the skin"},
            {"label": "Response largest in dermal cells", "sub": "fibroblast, endothelial, Schwann"},
            {"label": "Barrier trigger is a hypothesis", "sub": "the authors' own inference"},
        ],
    },
    # Slide 11, chapter 3: the 16 actives tested on people, split by the route
    # the review lists them under. No connectors: the three routes are parallel
    # categories, not a sequence. The names in the sub lines are the compounds
    # as they appear in Table 1 of He 2023.
    "actives_routes": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "Taken by mouth — 5", "sub": "Ceramide, retinol, hyaluronic acid, astaxanthin, Gly-Pro-Hyp"},
            {"label": "Applied to the skin — 10", "sub": "AZ, EGCG, vitamin C, melatonin, protocatechuic acid, bakuchiol, rhamnose, TA-III, 10-HSA, glycolic acid", "accent": True},
            {"label": "Injected into the face — 1", "sub": "PLLA"},
        ],
    },
    # Slide 12, chapter 3: which route each measured sign comes from. The
    # collagen signs are the oral and injected actives; the topical ones measure
    # ROS. The last tile is the size gate, with the molecular weights Bos lists.
    "actives_tension": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "Collagen signs — by mouth", "sub": "Retinol ↑, hyaluronic acid ↑, Gly-Pro-Hyp ↓ degradation"},
            {"label": "Collagen sign — injected", "sub": "PLLA ↑ synthesis, injected into the face"},
            {"label": "Applied to the skin — ROS signs", "sub": "AZ, EGCG, vitamin C, melatonin ↓ ROS; bakuchiol ↓ oxidation"},
            {"label": "Size gate: under 500 Da", "sub": "Bos: the drugs that work topically are all under 500 Da; cyclosporin 1202 Da is not effective on skin"},
        ],
    },
    # Slide 13, chapter 4: the Mechanism 1 chain with the node a product has to
    # intervene at. The marked node is ROS, the step the topically applied
    # actives are measured on in He Table 1.
    "m1_intervention": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "Ultraviolet light", "sub": "penetrates into the living dermis", "then": "generates"},
            {"label": "ROS", "sub": "the node the topical antioxidants are measured on", "accent": True, "then": "activates"},
            {"label": "AP-1 → MMP enzymes", "sub": "the enzyme step", "then": "cuts"},
            {"label": "Collagen fragmentation", "sub": "the visible sign in the dermis"},
        ],
    },
    # Slide 14, chapter 4: the Mechanism 2 chain with the node a product has to
    # intervene at. The marked node is NF-κB, in the layer a cream reaches.
    "m2_intervention": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "Aged dermis", "sub": "shifts to IL-17", "then": "releases"},
            {"label": "IL-17", "sub": "the signal made in the dermis", "then": "activates"},
            {"label": "NF-κB", "sub": "the switch in the epidermal cells", "accent": True, "then": "keeps on"},
            {"label": "Chronic inflammation", "sub": "the visible sign in the epidermis"},
        ],
    },
    # Slide 15, chapter 4: the route the product has to take for both mechanisms.
    "route_requirement": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "Reach the dermis — Mechanism 1", "sub": "ROS sits in the living dermis, under the cornified layer"},
            {"label": "Reach the epidermis — Mechanism 2", "sub": "NF-κB runs in the epidermal cells"},
            {"label": "Pass the gates", "sub": "under 500 Da, lipid-balanced, appendageal route is 0.1% of the surface", "accent": True},
        ],
    },
    # Slide 16, chapter 5: the design rule as one chain, so the rule reads as a
    # route the product takes: the node the mechanism sits at, the layer that
    # node is in, and the gates the product has to pass to get there. The marked
    # tile is the gates, because that is the rule the slide states.
    "rule_panel": {
        "canvas": (350, 250),
        "label_size": 11.0, "sub_size": 8.0, "conn_size": 9.0,
        "box_w": 300.0, "gap": 15.0, "pad": 4.5,
        "pad_top_factor": 1.0, "pad_bottom_factor": 1.7, "block_gap": 2.0,
        "nodes": [
            {"label": "Where the mechanism sits", "sub": "Mechanism 1: ROS in the dermis. Mechanism 2: NF-κB in the living epidermis.",
             "then": "the product must reach"},
            {"label": "The layer it must reach", "sub": "the dermis and the living epidermis, both under the cornified layer",
             "then": "and it enters by"},
            {"label": "Passing the gates", "sub": "under 500 Da, lipid-balanced; appendageal route is 0.1% of the surface", "accent": True},
        ],
    },
}


def main():
    names = sys.argv[1:] or list(FIGURES)
    os.makedirs(FIGURE_DIR, exist_ok=True)
    for name in names:
        spec = FIGURES[name]
        w, h = spec["canvas"]
        plan = plan_chain(spec["nodes"], w, h,
                          label_size=spec.get("label_size", 14.0),
                          sub_size=spec.get("sub_size", 10.0),
                          conn_size=spec.get("conn_size", 11.0),
                          box_w=spec.get("box_w", 250.0),
                          gap=spec.get("gap", 24.0),
                          pad=spec.get("pad", 10.0),
                          pad_top_factor=spec.get("pad_top_factor", 1.2),
                          pad_bottom_factor=spec.get("pad_bottom_factor", 2.4),
                          block_gap=spec.get("block_gap", 2.0))
        out = os.path.join(FIGURE_DIR, f"{name}.png")
        draw(plan, out)
        size = trim(out)
        pw, ph = trimmed_pt(size)
        print(f"{name} -> {out}  {w}x{h} pt canvas  trimmed {size[0]}x{size[1]} px = {pw}x{ph} pt"
              f"  label {plan['boxes'][0]['label_size']:.1f} pt"
              f"  sub {plan['boxes'][0]['sub_size']:.1f} pt"
              f"  bottom clearance {plan['boxes'][0]['pad_bottom']:.1f} pt")


if __name__ == "__main__":
    main()
