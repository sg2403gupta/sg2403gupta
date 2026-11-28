
def node_y(index: int, side: int) -> int:
    count = len(ITEMS[side::2])
    row = index // 2
    return round(CENTER_Y + (row - (count - 1) / 2) * ROW_GAP)


def connector_end(x: int, y: int) -> tuple[float, float]:
    dx, dy = x - CENTER_X, y - CENTER_Y
    distance = (dx * dx + dy * dy) ** 0.5 or 1
    return CENTER_X + dx / distance * RING_RADIUS, CENTER_Y + dy / distance * RING_RADIUS


def nodes() -> str:
    chunks: list[str] = []
    for i, (name, detail) in enumerate(ITEMS):
        side = i % 2
        x = NODE_X[side]
        y = node_y(i, side)
        start_x, start_y = connector_end(x, y)
        path = f"M{start_x:.1f},{start_y:.1f} L{x},{y}"
        anchor = "end" if side == 0 else "start"
        text_x = x - 20 if side == 0 else x + 20
        delay = i * 0.45
        chunks.append(f"""<path class="wire" d="{path}"/>
          <path class="particle" style="animation-delay:{delay:.2f}s" d="{path}" pathLength="100"/>
          <circle class="node-dot" cx="{x}" cy="{y}" r="5" style="animation-delay:{delay:.2f}s"/>
          <text x="{text_x}" y="{y-5}" text-anchor="{anchor}" class="node-title">{esc(name)}</text>
          <text x="{text_x}" y="{y+17}" text-anchor="{anchor}" class="node-detail">{esc(detail)}</text>""")
    return "\n".join(chunks)


def sparkles() -> str:
    points = [(460, 190, CYAN, 0), (730, 205, PURPLE, 1.1), (440, 490, GREEN, 1.8),
              (770, 470, CYAN, 0.7), (600, 170, PURPLE, 2.2), (535, 540, BLUE, 1.4),
              (690, 545, GREEN, 2.8)]
    return "\n".join(
        f'<circle class="spark" cx="{x}" cy="{y}" r="{r}" fill="{color}" style="animation-delay:{delay}s"/>'
        for x, y, color, delay in points
        for r in (2.2,)
    )


STYLE = f"""
text {{ font-family: {MONO}; }}
.brand {{ font-size:30px; font-weight:750; letter-spacing:1.5px; fill:{FG}; }}
.subtitle {{ font-size:15px; fill:{MUTED}; }}
.prompt {{ fill:{CYAN}; }}
.topright {{ font-size:15px; font-weight:700; letter-spacing:2px; fill:{CYAN}; }}
.location {{ font-size:12px; fill:{MUTED}; }}
.divider {{ stroke:{LINE}; stroke-width:1; }}
.wire {{ fill:none; stroke:{DIM}; stroke-width:1.4; stroke-dasharray:3 6; opacity:.75; }}
.particle {{ fill:none; stroke:{CYAN}; stroke-width:3; stroke-linecap:round; stroke-dasharray:7 200; animation:travel 5s linear infinite; }}
.node-dot {{ fill:{BG}; stroke:{GREEN}; stroke-width:2; animation:pulse 3.5s ease-in-out infinite; }}
.node-title {{ font-size:17px; font-weight:700; fill:{FG}; }}
.node-detail {{ font-size:11.5px; fill:{MUTED}; }}
.ring {{ fill:none; transform-box:fill-box; transform-origin:center; }}
.ring-a {{ stroke:{CYAN}; stroke-opacity:.55; stroke-width:1.5; stroke-dasharray:2 12; animation:spin 75s linear infinite; }}
.ring-b {{ stroke:{PURPLE}; stroke-opacity:.55; stroke-width:1.5; stroke-dasharray:1 17; animation:spin 55s linear infinite reverse; }}
.aura {{ animation:breathe 5s ease-in-out infinite; }}
.dashboard-float {{ animation:float 6s ease-in-out infinite; }}
.center-caption {{ font-size:10px; letter-spacing:2px; fill:{MUTED}; }}
.mini-label {{ font-size:6px; fill:{MUTED}; }}
.mini-value {{ font-size:9px; font-weight:700; fill:{FG}; }}
.spark {{ opacity:0; animation:twinkle 3.8s ease-in-out infinite; }}
.cursor {{ fill:{CYAN}; animation:blink 1s steps(1) infinite; }}
@keyframes travel {{ 0% {{stroke-dashoffset:8;}} 55%,100% {{stroke-dashoffset:-100;}} }}
@keyframes pulse {{ 0%,100% {{r:4; opacity:.65;}} 50% {{r:7; opacity:1;}} }}
@keyframes spin {{ to {{transform:rotate(360deg);}} }}
@keyframes breathe {{ 0%,100% {{opacity:.45;}} 50% {{opacity:1;}} }}
@keyframes float {{ 0%,100% {{transform:translateY(0);}} 50% {{transform:translateY(-8px);}} }}
@keyframes twinkle {{ 0%,100% {{opacity:0;}} 50% {{opacity:.9;}} }}
@keyframes blink {{ 0%,49% {{opacity:1;}} 50%,100% {{opacity:0;}} }}
"""


def render() -> str:
    description = (
        "Animated GitHub profile banner for Shubham Gupta, Data Analyst in Lucknow, India. "
        "Skills include SQL, Power BI, Excel, Python, statistics and data cleaning. "
        "Projects include GlobalStore, Insurance Analytics, HR Attrition and Recruitment MIS."
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
      width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}"
      role="img" aria-labelledby="title description">
      <title id="title">Shubham Gupta | Data Analyst</title>
      <desc id="description">{esc(description)}</desc>
      <style>{STYLE}</style>
      {background()}
      {header()}
      {nodes()}
      {sparkles()}
      <circle class="aura" cx="{CENTER_X}" cy="{CENTER_Y}" r="{RING_RADIUS+30}" fill="url(#glowCyan)"/>
      <circle class="ring ring-a" cx="{CENTER_X}" cy="{CENTER_Y}" r="{RING_RADIUS}"/>
      <circle class="ring ring-b" cx="{CENTER_X}" cy="{CENTER_Y}" r="{RING_RADIUS-24}"/>
      {center_art()}
    </svg>
    """


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    svg = render()
    OUTPUT.write_text(svg, encoding="utf-8")
    print(f"Created: {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size:,} bytes)")
    if not PORTRAIT.exists():
        print("Optional: add a transparent PNG at assets/shubham-avatar.png to use your portrait.")


if __name__ == "__main__":
    main()
