import datetime
import html
import os

# Tokyo Night palette on GitHub Dark card background
BG = "#0d1117"
TOPBAR_BG = "#161b22"
BORDER = "#30363d"
KEY_COLOR = "#e0af68"      # Amber
VAL_COLOR = "#7aa2f7"      # Blue
ACCENT_CYAN = "#7dcfff"    # Cyan
ACCENT_GREEN = "#9ece6a"   # Green
ACCENT_PURPLE = "#bb9af7"  # Purple
DOT_COLOR = "#414868"      # Muted dots
TEXT_COLOR = "#c0caf5"     # Soft white-blue
MUTED_TEXT = "#8b949e"


def calc_uptime(birth: datetime.date, today: datetime.date) -> str:
    years = today.year - birth.year
    months = today.month - birth.month
    days = today.day - birth.day
    if days < 0:
        months -= 1
        prev_month = today.replace(day=1) - datetime.timedelta(days=1)
        days += prev_month.day
    if months < 0:
        years -= 1
        months += 12
    return f"{years} years, {months} months, {days} days"


def make_kv(key: str, val: str, width: int = 72, val_color: str = VAL_COLOR) -> list[tuple[str, str]]:
    prefix = ". "
    key_part = f"{key}: "
    dots_len = max(2, width - len(prefix) - len(key_part) - len(val) - 1)
    dots = "." * dots_len + " "
    return [
        (DOT_COLOR, prefix),
        (KEY_COLOR, key_part),
        (DOT_COLOR, dots),
        (val_color, val),
    ]


def make_header(title: str, width: int = 72) -> list[tuple[str, str]]:
    if title.startswith("luigi@"):
        dashes = "-" * max(3, width - len(title) - 1)
        user, host = title.split("@", 1)
        return [
            (ACCENT_CYAN, user),
            (TEXT_COLOR, "@"),
            (ACCENT_PURPLE, host),
            (DOT_COLOR, " " + dashes),
        ]
    label = f"- {title} "
    dashes = "-" * max(3, width - len(label))
    return [(TEXT_COLOR, label), (DOT_COLOR, dashes)]


def build_svg(today: datetime.date) -> str:
    uptime = calc_uptime(datetime.date(2006, 11, 27), today)
    w = 72

    rows: list[list[tuple[str, str]]] = [
        [(ACCENT_GREEN, "➜ "), (ACCENT_CYAN, "~ "), (MUTED_TEXT, "neofetch --profile luigi")],
        [(DOT_COLOR, " ")],
        make_header("luigi@verderio", w),
        make_kv("Host", "Insper · B.S. Computer Science (2026)", w),
        make_kv("Uptime", uptime, w),
        make_kv("Kernel", "PIBIC-Tech Researcher · InsperSEC Blue Team", w),
        make_kv("Focus", "Cybersecurity, Data Science, AI Tooling", w, ACCENT_CYAN),
        make_kv("IDE", "VS Code, Antigravity, Linux CLI", w),
        [(DOT_COLOR, ".")],
        make_kv("Languages.Code", "Python, C++, JavaScript, SQL, PHP", w),
        make_kv("Tools.Infra", "FastAPI, React, CMake, Linux, PostgreSQL", w),
        make_kv("Languages.Human", "Portuguese (Native), English (B2)", w),
        [(DOT_COLOR, ".")],
        make_kv("Interests", "Security Tooling, ML Clustering, Startups", w, ACCENT_GREEN),
        [(DOT_COLOR, ".")],
        make_header("Contact", w),
        make_kv("Email", "luigiverderio@hotmail.com", w),
        make_kv("LinkedIn", "linkedin.com/in/luigiverderio", w),
        make_kv("GitHub", "github.com/Luigiverderio", w),
        [(DOT_COLOR, ".")],
    ]

    line_height = 20
    top_pad = 64
    svg_width = 680
    svg_height = top_pad + len(rows) * line_height + 34

    lines_svg = []
    for idx, row in enumerate(rows):
        y = top_pad + idx * line_height
        tspans = "".join(
            f'<tspan fill="{c}">{html.escape(t)}</tspan>' for c, t in row
        )
        lines_svg.append(
            f'  <text x="28" y="{y}" xml:space="preserve">{tspans}</text>'
        )

    swatch_y = svg_height - 26
    swatches = [BG, "#f7768e", ACCENT_GREEN, KEY_COLOR, VAL_COLOR, ACCENT_PURPLE, ACCENT_CYAN, TEXT_COLOR]
    swatch_rects = []
    for i, c in enumerate(swatches):
        sx = 28 + i * 26
        stroke = f' stroke="{BORDER}" stroke-width="1"' if i == 0 else ""
        swatch_rects.append(f'  <rect x="{sx}" y="{swatch_y}" width="26" height="11" rx="1.5" fill="{c}"{stroke}/>')

    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}">',
        f'  <style>',
        f'    text {{ font-family: "Cascadia Code", "Fira Code", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 13.5px; }}',
        f'    .title {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; font-size: 12px; font-weight: 600; }}',
        f'  </style>',
        f'  <rect x="1" y="1" width="{svg_width - 2}" height="{svg_height - 2}" rx="10" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>',
        f'  <path d="M 1 11 A 10 10 0 0 1 11 1 H {svg_width - 11} A 10 10 0 0 1 {svg_width - 1} 11 V 34 H 1 Z" fill="{TOPBAR_BG}"/>',
        f'  <line x1="1" y1="34" x2="{svg_width - 1}" y2="34" stroke="{BORDER}" stroke-width="1"/>',
        f'  <circle cx="20" cy="17.5" r="5.5" fill="#f7768e"/>',
        f'  <circle cx="38" cy="17.5" r="5.5" fill="#e0af68"/>',
        f'  <circle cx="56" cy="17.5" r="5.5" fill="#9ece6a"/>',
        f'  <text class="title" x="{svg_width // 2}" y="22" text-anchor="middle" fill="{MUTED_TEXT}">luigi@verderio — zsh</text>',
        *lines_svg,
        *swatch_rects,
        '</svg>',
    ])


if __name__ == "__main__":
    brt = datetime.timezone(datetime.timedelta(hours=-3))
    today = datetime.datetime.now(brt).date()
    svg = build_svg(today)
    out_path = os.environ.get("OUT_SVG", "profile-card.svg")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Generated {out_path} ({len(svg)} bytes)")
