"""Chunky early 2000s style icons for the Hillside 2001 theme.

Every icon is drawn on a 16 unit grid with a vertical gloss gradient, a dark
outline and a soft highlight. ICONS maps an icon name to its SVG body and
MAPPING maps the IDE's own icon paths to those names.
"""

# light, mid, outline
C = {
    "Y": ("#FFF3B0", "#F2C14E", "#A87A10"),
    "B": ("#BFD8FF", "#3E7BE0", "#1B3F95"),
    "G": ("#C8F5A8", "#3DB83D", "#16761A"),
    "R": ("#FFB8A0", "#E0461B", "#8E1C00"),
    "O": ("#FFE0A8", "#F29A1E", "#8B4A00"),
    "P": ("#EBC8FF", "#9B3FB5", "#5E1E78"),
    "S": ("#FFFFFF", "#C9C6BA", "#5F5D55"),
    "W": ("#FFFFFF", "#E3EAF7", "#6E7FA8"),
    "K": ("#4A4A4A", "#000000", "#1A1A1A"),
    "I": ("#B9C8E8", "#8FA3D6", "#5F7096"),
}

DEFS = "".join(
    f'<linearGradient id="g{k}" x1="0" y1="0" x2="0" y2="1">'
    f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    for k, (a, b, _) in C.items()
)
GLOSS = '<ellipse cx="8" cy="5" rx="4" ry="2" fill="#fff" opacity=".55"/>'


def _o(c: str) -> str:
    return C[c][2]


def folder(c: str = "Y") -> str:
    return (f'<path d="M.5 2.5h5l1.5 1.5h8.5v10.5H.5z" fill="{C[c][1]}" stroke="{_o(c)}" stroke-linejoin="round"/>'
            f'<path d="M.5 14.5l2-8h13l-2 8z" fill="url(#g{c})" stroke="{_o(c)}" stroke-linejoin="round"/>'
            '<path d="M3 7.5h11.5" stroke="#fff" opacity=".7"/>')


def page(badge: str = "") -> str:
    return ('<path d="M3.5 1.5h6l3 3v10h-9z" fill="url(#gW)" stroke="#6E7FA8" stroke-linejoin="round"/>'
            '<path d="M9.5 1.5v3h3" fill="#C9D6F2" stroke="#6E7FA8" stroke-linejoin="round"/>' + badge)


def ball(c: str) -> str:
    return f'<circle cx="8" cy="8" r="6.5" fill="url(#g{c})" stroke="{_o(c)}"/>{GLOSS}'


def box(c: str, inner: str = "") -> str:
    return f'<rect x="1.5" y="1.5" width="13" height="13" rx="3" fill="url(#g{c})" stroke="{_o(c)}"/>{GLOSS}{inner}'


def cube(c: str) -> str:
    light, mid, out = C[c]
    return (f'<path d="M8 1.5l6 3-6 3-6-3z" fill="{light}" stroke="{out}" stroke-linejoin="round"/>'
            f'<path d="M2 4.5l6 3v7l-6-3z" fill="{mid}" stroke="{out}" stroke-linejoin="round"/>'
            f'<path d="M14 4.5l-6 3v7l6-3z" fill="{out}" stroke="{out}" stroke-linejoin="round" opacity=".85"/>')


def gem(c: str) -> str:
    return (f'<path d="M8 1.5l6 6.5-6 6.5-6-6.5z" fill="url(#g{c})" stroke="{_o(c)}" stroke-linejoin="round"/>'
            '<path d="M8 3.5l3 3.5H5z" fill="#fff" opacity=".5"/>')


def gear(c: str = "S") -> str:
    teeth = "".join(f'<rect x="6.6" y="0.8" width="2.8" height="4" rx=".6" transform="rotate({i * 45} 8 8)"/>' for i in range(8))
    return (f'<g fill="url(#g{c})" stroke="{_o(c)}">{teeth}</g>'
            f'<circle cx="8" cy="8" r="5" fill="url(#g{c})" stroke="{_o(c)}"/>'
            '<circle cx="8" cy="8" r="2.2" fill="#3E7BE0" stroke="#1B3F95"/>')


def stroke2(d: str, color: str, out: str, w: float = 2.2) -> str:
    """Draw a path as a colored stroke over a slightly wider outline stroke."""
    return (f'<path d="{d}" fill="none" stroke="{out}" stroke-width="{w + 1.4}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def window(screen: str, prompt: str) -> str:
    return ('<rect x="1.5" y="2.5" width="13" height="11" rx="1.5" fill="#000" stroke="#0C2A7A"/>'
            '<path d="M1.5 4a1.5 1.5 0 0 1 1.5-1.5h10a1.5 1.5 0 0 1 1.5 1.5v1h-13z" fill="url(#gB)" stroke="#0C2A7A"/>'
            f'<path d="M3.5 7.5l2 1.5-2 1.5" fill="none" stroke="{screen}" stroke-width="1.3"/>'
            f'<rect x="7" y="10" width="4" height="1.3" fill="{prompt}"/>')


PLAY = '<path d="M6.3 4.8v6.4l5-3.2z" fill="#fff" stroke="#16761A" stroke-width=".6" stroke-linejoin="round"/>'
BUG = ('<path d="M3 6l2 1M3 10h2M3.5 13.5l2-1.5M13 6l-2 1M13 10h-2M12.5 13.5l-2-1.5M6 2.5l1 1.5M10 2.5l-1 1.5" stroke="#16761A" stroke-width="1.2" stroke-linecap="round"/>'
       '<ellipse cx="8" cy="9.5" rx="3.5" ry="4.5" fill="url(#gG)" stroke="#16761A"/>'
       '<circle cx="8" cy="5" r="2.2" fill="#2F6B35" stroke="#16761A"/><path d="M8 6v7.5" stroke="#16761A"/>')
TERMINAL = window("#2FD12F", "#C0C0C0")
PYCONSOLE = window("#FFC83C", "#5C9DFF")
CLOSE_X = '<path d="M5.5 5.5l5 5M10.5 5.5l-5 5" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>'

ICONS = {
    "folder": folder("Y"), "module": folder("B"), "sourceRoot": folder("B"), "testRoot": folder("G"),
    "resourcesRoot": folder("P"), "excludeRoot": folder("R"),
    "package": folder("Y") + '<rect x="9" y="9" width="4" height="3" rx=".5" fill="url(#gB)" stroke="#1B3F95"/>',
    "text": page('<path d="M5 7h5M5 9h5M5 11h3.5" stroke="#8FA3D6"/>'),
    "unknown": page(),
    "python": page('<rect x="4.5" y="6.5" width="4.5" height="4.5" rx="1.2" fill="#3C6FD8" stroke="#1B3F95" stroke-width=".7"/>'
                   '<rect x="7" y="9" width="4.5" height="4.5" rx="1.2" fill="#F7C83C" stroke="#A87A10" stroke-width=".7"/>'),
    "json": page('<path d="M7 6.5c-1.2 0-1 1.2-1 2s-.3 1-1 1c.7 0 1 .2 1 1s-.2 2 1 2M9 6.5c1.2 0 1 1.2 1 2s.3 1 1 1c-.7 0-1 .2-1 1s.2 2-1 2" fill="none" stroke="#1B5FD8" stroke-width="1.1"/>'),
    "yaml": page('<path d="M5 7h6" stroke="#3DB83D" stroke-width="1.4"/><path d="M6 9.5h5" stroke="#3E7BE0" stroke-width="1.4"/><path d="M6 12h4" stroke="#F29A1E" stroke-width="1.4"/>'),
    "markdown": page('<rect x="4.5" y="7" width="7" height="5" rx="1" fill="url(#gB)" stroke="#1B3F95"/><path d="M6 11V8.3l1 1.3 1-1.3V11M9.6 8v3m-.9-1 .9 1 .9-1" fill="none" stroke="#fff" stroke-width=".8"/>'),
    "html": page('<circle cx="8" cy="10" r="3.2" fill="url(#gB)" stroke="#1B3F95"/><path d="M6.4 8.6c1 .2 1 1.2 2 1.2s.6 1.2 0 2" fill="none" stroke="#3DB83D" stroke-width="1.1"/>'),
    "xml": page('<path d="M6.5 7.5L5 9.8l1.5 2.2M9.5 7.5l1.5 2.3-1.5 2.2" fill="none" stroke="#E26E00" stroke-width="1.3"/>'),
    "config": page(f'<g transform="translate(4.2 6.2) scale(.48)">{gear()}</g>'),
    "class": cube("O"), "field": cube("B"), "method": gem("P"), "function": gem("P"),
    "variable": ball("B"), "parameter": ball("G"), "property": ball("Y"),
    "run": ball("G") + PLAY, "debug": BUG,
    "stop": box("R", '<rect x="5.5" y="5.5" width="5" height="5" rx="1" fill="#fff"/>'),
    "suspend": box("B", '<rect x="5" y="4.5" width="2" height="7" rx=".6" fill="#fff"/><rect x="9" y="4.5" width="2" height="7" rx=".6" fill="#fff"/>'),
    "restart": stroke2("M12.5 8a4.5 4.5 0 1 1-1.4-3.3", "#3DB83D", "#16761A") + '<path d="M9.3 2.5l3.7.3-.6 3.6z" fill="#3DB83D" stroke="#16761A" stroke-width=".8" stroke-linejoin="round"/>',
    "search": stroke2("M10.5 10.5l3.5 3.5", "#C9C6BA", "#5F5D55", 2.4) + '<circle cx="7" cy="7" r="4.8" fill="url(#gB)" stroke="#5F5D55" stroke-width="1.6"/><ellipse cx="6" cy="5.5" rx="2.2" ry="1.3" fill="#fff" opacity=".7"/>',
    "settings": gear(),
    "add": '<path d="M6 2.5h4v3.5h3.5v4H10v3.5H6V10H2.5V6H6z" fill="url(#gG)" stroke="#16761A" stroke-linejoin="round"/>',
    "remove": '<path d="M2.5 6h11v4h-11z" fill="url(#gR)" stroke="#8E1C00" stroke-linejoin="round"/>',
    "warning": '<path d="M8 1.5l7 12.5H1z" fill="url(#gY)" stroke="#A87A10" stroke-linejoin="round"/><rect x="7.1" y="5.5" width="1.8" height="4.5" rx=".6" fill="#1A1A1A"/><circle cx="8" cy="11.8" r="1" fill="#1A1A1A"/>',
    "error": ball("R") + CLOSE_X,
    "information": ball("B") + '<circle cx="8" cy="4.8" r="1.1" fill="#fff"/><rect x="7.1" y="6.8" width="1.8" height="5" rx=".6" fill="#fff"/>',
    "ok": ball("G") + '<path d="M5 8.2l2 2 4-4.2" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "bell": '<path d="M8 1.8c-2.8 0-4 2.2-4 4.7v3.3l-1.5 2.2h11L12 9.8V6.5c0-2.5-1.2-4.7-4-4.7z" fill="url(#gY)" stroke="#A87A10" stroke-linejoin="round"/><circle cx="8" cy="13.4" r="1.4" fill="#F29A1E" stroke="#8B4A00" stroke-width=".7"/>',
    "monitor": '<rect x="1.5" y="2" width="13" height="9.5" rx="1" fill="url(#gS)" stroke="#5F5D55"/><rect x="3" y="3.5" width="10" height="6.5" fill="url(#gB)" stroke="#1B3F95" stroke-width=".7"/><path d="M5 14.5h6l-1-3H6z" fill="url(#gS)" stroke="#5F5D55" stroke-linejoin="round"/>',
    "terminal": TERMINAL, "pythonConsole": PYCONSOLE,
    "todo": '<rect x="2.5" y="1.5" width="11" height="13" rx="1" fill="url(#gY)" stroke="#A87A10"/>'
            + stroke2("M4.5 5l1 1 2-2", "#3DB83D", "#16761A", 1.2) + '<path d="M9 5h3M9 9h3M9 12h3" stroke="#A87A10"/>'
            + stroke2("M4.5 9l1 1 2-2", "#3DB83D", "#16761A", 1.2),
    "bookmark": '<path d="M4.5 1.5h7v13l-3.5-3-3.5 3z" fill="url(#gR)" stroke="#8E1C00" stroke-linejoin="round"/>',
    "commit": stroke2("M3 8.5l3.2 3.2L13 4.5", "#3DB83D", "#16761A", 2.4),
    "branch": '<path d="M5 4v8M5 9c0-2.5 6-1.5 6-4.5" fill="none" stroke="#5F5D55" stroke-width="1.6"/>'
              '<circle cx="5" cy="3.5" r="2" fill="url(#gB)" stroke="#1B3F95"/><circle cx="5" cy="12.5" r="2" fill="url(#gB)" stroke="#1B3F95"/><circle cx="11" cy="4" r="2" fill="url(#gO)" stroke="#8B4A00"/>',
    "push": '<path d="M8 1.5l5.5 6H10v7H6v-7H2.5z" fill="url(#gG)" stroke="#16761A" stroke-linejoin="round"/>',
    "update": '<path d="M8 14.5l5.5-6H10v-7H6v7H2.5z" fill="url(#gB)" stroke="#1B3F95" stroke-linejoin="round"/>',
    "merge": '<path d="M4 2v4c0 3 4 3 4 6v2.5M12 2v4c0 3-4 3-4 6" fill="none" stroke="#5F5D55" stroke-width="1.6"/><circle cx="4" cy="3" r="2" fill="url(#gB)" stroke="#1B3F95"/><circle cx="12" cy="3" r="2" fill="url(#gO)" stroke="#8B4A00"/><circle cx="8" cy="13" r="2" fill="url(#gG)" stroke="#16761A"/>',
    "structure": '<path d="M8 5v3M4 8h8M4 8v3M12 8v3" fill="none" stroke="#5F5D55" stroke-width="1.3"/>'
                 '<rect x="5.5" y="1.5" width="5" height="4" rx="1" fill="url(#gB)" stroke="#1B3F95"/>'
                 '<rect x="1.5" y="10.5" width="5" height="4" rx="1" fill="url(#gY)" stroke="#A87A10"/><rect x="9.5" y="10.5" width="5" height="4" rx="1" fill="url(#gY)" stroke="#A87A10"/>',
    "packages": cube("O") + '<path d="M5 3l6 3" stroke="#fff" stroke-width="1.2" opacity=".8"/>',
    "project": folder("Y") + '<rect x="8.5" y="8.5" width="4.5" height="3.5" fill="url(#gB)" stroke="#1B3F95" stroke-width=".8"/>',
    "win_close": box("R", CLOSE_X),
    "win_close_off": box("I", CLOSE_X),
    "win_min": box("B", '<rect x="4.5" y="10" width="5" height="1.8" fill="#fff"/>'),
    "win_min_off": box("I", '<rect x="4.5" y="10" width="5" height="1.8" fill="#fff"/>'),
    "win_max": box("B", '<rect x="4.5" y="4.5" width="7" height="7" fill="none" stroke="#fff" stroke-width="1.2"/><rect x="4.5" y="4.5" width="7" height="1.8" fill="#fff"/>'),
    "win_max_off": box("I", '<rect x="4.5" y="4.5" width="7" height="7" fill="none" stroke="#fff" stroke-width="1.2"/><rect x="4.5" y="4.5" width="7" height="1.8" fill="#fff"/>'),
    "win_restore": box("B", '<rect x="4" y="6.5" width="5.5" height="5" fill="none" stroke="#fff" stroke-width="1.1"/><path d="M6.5 6.5V4.5H12v5h-2.5" fill="none" stroke="#fff" stroke-width="1.1"/>'),
    "win_restore_off": box("I", '<rect x="4" y="6.5" width="5.5" height="5" fill="none" stroke="#fff" stroke-width="1.1"/><path d="M6.5 6.5V4.5H12v5h-2.5" fill="none" stroke="#fff" stroke-width="1.1"/>'),
}

ICONS.update({
    "db": '<path d="M2.5 4v8c0 1.4 2.5 2.5 5.5 2.5s5.5-1.1 5.5-2.5V4" fill="url(#gB)" stroke="#1B3F95"/>'
          '<path d="M2.5 8c0 1.4 2.5 2.5 5.5 2.5s5.5-1.1 5.5-2.5" fill="none" stroke="#1B3F95"/>'
          '<ellipse cx="8" cy="4" rx="5.5" ry="2.5" fill="#BFD8FF" stroke="#1B3F95"/>',
    "data": '<path d="M2.5 4v8c0 1.4 2.5 2.5 5.5 2.5s5.5-1.1 5.5-2.5V4" fill="url(#gG)" stroke="#16761A"/>'
            '<path d="M2.5 8c0 1.4 2.5 2.5 5.5 2.5s5.5-1.1 5.5-2.5" fill="none" stroke="#16761A"/>'
            '<ellipse cx="8" cy="4" rx="5.5" ry="2.5" fill="#C8F5A8" stroke="#16761A"/>',
    "chip": '<path d="M5 1v14M8 1v14M11 1v14M1 5h14M1 8h14M1 11h14" stroke="#A87A10" stroke-width="1.4"/>'
            '<rect x="3" y="3" width="10" height="10" rx="1.2" fill="#3A3A3A" stroke="#000"/>'
            '<rect x="5.5" y="5.5" width="5" height="5" fill="url(#gY)"/>',
    "code": box("B", '<path d="M6 4.5L3.5 8 6 11.5M10 4.5l2.5 3.5-2.5 3.5" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'),
    "braces": box("P", '<path d="M6.5 4c-1.5 0-1.3 1.5-1.3 2.5S4.8 8 4 8c.8 0 1.2.5 1.2 1.5S5 12 6.5 12M9.5 4c1.5 0 1.3 1.5 1.3 2.5s.4 1.5 1.2 1.5c-.8 0-1.2.5-1.2 1.5s.2 2.5-1.3 2.5" fill="none" stroke="#fff" stroke-width="1.5"/>'),
    "globe": ball("B") + '<path d="M4 5c1.5 0 2 1 3 1.5s0 2 1 2.5-1 3 0 4M10 3c0 1.5 2 1.5 2.5 3s-1 2-.5 3.5" fill="none" stroke="#3DB83D" stroke-width="1.6" stroke-linecap="round"/>',
    "wrench": stroke2("M3.5 12.5l6-6", "#C9C6BA", "#5F5D55", 2.6)
              + '<path d="M9 2.8a3.6 3.6 0 1 0 4.2 4.2l-2.3.4-1.9-1.9z" fill="url(#gS)" stroke="#5F5D55" stroke-linejoin="round"/>',
    "picture": '<rect x="1.5" y="2.5" width="13" height="11" rx="1" fill="#fff" stroke="#5F5D55"/><rect x="3" y="4" width="10" height="8" fill="url(#gB)"/>'
               '<path d="M3 12c2-3 5-3.5 10-2v2z" fill="#3DB83D"/><circle cx="11" cy="6" r="1.4" fill="#FFE27A"/>',
    "window": '<rect x="1.5" y="2.5" width="13" height="11" rx="1.5" fill="#fff" stroke="#0C2A7A"/>'
              '<path d="M1.5 4a1.5 1.5 0 0 1 1.5-1.5h10a1.5 1.5 0 0 1 1.5 1.5v1.5h-13z" fill="url(#gB)" stroke="#0C2A7A"/>'
              '<rect x="11" y="3.2" width="2.4" height="1.8" rx=".4" fill="#E0461B"/><path d="M4 8h8M4 10.5h5" stroke="#8FA3D6"/>',
    "migrate": '<path d="M4.5 1.5l3.5 4H6v8.5H3V5.5H1z" fill="url(#gG)" stroke="#16761A" stroke-linejoin="round"/>'
               '<path d="M11.5 14.5l3.5-4h-2V2h-3v8.5H8z" fill="url(#gB)" stroke="#1B3F95" stroke-linejoin="round"/>',
    "lock": stroke2("M5 7.5V5a3 3 0 0 1 6 0v2.5", "#C9C6BA", "#5F5D55", 1.6)
            + '<rect x="2.5" y="7" width="11" height="7.5" rx="1.2" fill="url(#gY)" stroke="#A87A10"/><path d="M8 9.5v2.5" stroke="#1A1A1A" stroke-width="1.6" stroke-linecap="round"/>',
    "bubble": '<path d="M1.5 3.5a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H7l-3.5 3v-3a2 2 0 0 1-2-2z" fill="url(#gY)" stroke="#A87A10" stroke-linejoin="round"/>'
              '<circle cx="5" cy="6.5" r="1" fill="#8B4A00"/><circle cx="8" cy="6.5" r="1" fill="#8B4A00"/><circle cx="11" cy="6.5" r="1" fill="#8B4A00"/>',
    "sparkle": '<path d="M8 .8l1.9 5.3L15.2 8l-5.3 1.9L8 15.2l-1.9-5.3L.8 8l5.3-1.9z" fill="url(#gP)" stroke="#5E1E78" stroke-linejoin="round"/>',
    "bolt": '<path d="M9.5 .8L2.8 9h4.6L6 15.2l7.2-8.7H8.6z" fill="url(#gY)" stroke="#A87A10" stroke-linejoin="round"/>',
    "notebook": '<rect x="3.5" y="1.5" width="10" height="13" rx="1" fill="url(#gO)" stroke="#8B4A00"/>'
                '<rect x="6" y="4" width="5.5" height="3" fill="#fff"/><path d="M2 4h3M2 8h3M2 12h3" stroke="#5F5D55" stroke-width="1.4"/>',
    "pybadge": '<rect x="1.5" y="1.5" width="8" height="8" rx="2" fill="#3C6FD8" stroke="#1B3F95"/><circle cx="4" cy="4" r=".9" fill="#fff"/>'
               '<rect x="6.5" y="6.5" width="8" height="8" rx="2" fill="#F7C83C" stroke="#A87A10"/><circle cx="12" cy="12" r=".9" fill="#fff"/>',
    "container": '<rect x="1.5" y="4" width="13" height="8.5" rx=".6" fill="url(#gB)" stroke="#1B3F95"/><path d="M4 5.8v5M6.7 5.8v5M9.3 5.8v5M12 5.8v5" stroke="#1B3F95"/>',
    "clock": '<circle cx="8" cy="8" r="6.5" fill="url(#gW)" stroke="#5F5D55"/><path d="M8 4v4l3 2" fill="none" stroke="#1A1A1A" stroke-width="1.5" stroke-linecap="round"/>',
    "envelope": '<rect x="1.5" y="3.5" width="13" height="9" rx="1" fill="url(#gW)" stroke="#5F5D55"/><path d="M1.8 4l6.2 5 6.2-5" fill="none" stroke="#5F5D55"/>',
    "doc": page('<path d="M5 7h6M5 9h6M5 11h6M5 13h3.5" stroke="#3E7BE0" stroke-width="1.1"/>'),
    "log": page('<path d="M5 7h6M5 9h4.5M5 11h6M5 13h3.5" stroke="#F29A1E" stroke-width="1.1"/>'),
    "sheet": page('<rect x="5" y="6.5" width="6" height="6.5" fill="#C8F5A8" stroke="#16761A" stroke-width=".8"/><path d="M5 8.7h6M5 10.9h6M7 6.5v6.5M9 6.5v6.5" stroke="#16761A" stroke-width=".6"/>'),
    "worddoc": page('<rect x="4.5" y="6.3" width="7" height="2.2" fill="#3E7BE0"/><path d="M5 10h6M5 12h5" stroke="#8FA3D6"/>'),
    "pdf": page('<rect x="4.3" y="8" width="7.4" height="4.5" rx=".8" fill="#E0461B"/><path d="M5.5 9.5h5M5.5 11h3.5" stroke="#fff" stroke-width=".9"/>'),
    "hook": stroke2("M9 1.8v7.7a3 3 0 0 1-6 0V8", "#C9C6BA", "#5F5D55", 1.8) + '<circle cx="9" cy="2.3" r="1.5" fill="url(#gO)" stroke="#8B4A00"/>',
    "check": ball("G") + '<path d="M5 8.2l2 2 4-4.2" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "gearB": gear("B"), "gearO": gear("O"),
})


def emblem(name: str) -> str:
    """Return an icon shrunk to the lower right quarter, as a folder badge."""
    return f'<g transform="translate(4.8 4.8) scale(.7)" stroke-width="1.4">{ICONS[name]}</g>'


def on_page(name: str) -> str:
    return page(f'<g transform="translate(4.3 6) scale(.47)" stroke-width="2">{ICONS[name]}</g>')


# folder badge -> folder names, matched lowercase
FOLDERS = {
    "db": "db database databases repository repositories repo repos dao crud sql persistence",
    "data": "data datasets dataset fixtures seeds seed dumps",
    "chip": "core kernel engine internal common shared domain",
    "code": "src source sources lib libs app apps pkg",
    "cube": "models model entities entity orm",
    "braces": "schemas schema dto dtos types typings interfaces contracts serializers",
    "globe": "api apis routes routers router endpoints web http www public static i18n locales locale lang",
    "gearB": "services service providers handlers controllers usecases use_cases",
    "settings": "config configs configuration conf settings .vscode .idea .claude .platform .config",
    "wrench": "utils util helpers helper tools tooling misc support",
    "picture": "assets images img imgs media icons fonts resources res",
    "terminal": "scripts script bin cli commands command",
    "window": "templates template views view ui components layouts pages frontend widgets screens",
    "migrate": "migrations migration alembic versions upgrades",
    "lock": "auth authentication authorization security permissions secrets certs keys",
    "branch": ".git .github .gitlab .husky",
    "packages": "node_modules vendor packages dist build target out deps site-packages",
    "log": "logs log reports coverage htmlcov",
    "doc": "docs doc documentation wiki guides openspec",
    "bubble": "messages notifications notification chat",
    "sparkle": "ai ml llm agents agent prompts skills superpowers",
    "bolt": "events signals middleware middlewares listeners subscribers",
    "hook": "hooks",
    "notebook": "notebooks notebook jupyter",
    "pybadge": ".venv venv env virtualenv __pycache__ python",
    "container": "docker .docker deploy deployment infra k8s kubernetes helm terraform ops",
    "clock": "workers worker jobs tasks celery cron schedulers queue queues",
    "envelope": "email emails mail mailers",
    "check": "tests test __tests__ spec specs e2e integration unit testing mocks fakes",
}
FOLDER_COLOR = {"check": "G", "code": "B", "pybadge": "B"}
for badge, names in FOLDERS.items():
    ICONS[f"folder_{badge}"] = folder(FOLDER_COLOR.get(badge, "Y")) + emblem("class" if badge == "cube" else badge)

# file icon -> exact names or extensions (with a leading dot), matched lowercase
FILES = {
    "python": ".py .pyi .pyw", "markdown": ".md .markdown .rst", "json": ".json .jsonc .json5",
    "yaml": ".yaml .yml", "config": ".toml .ini .cfg .conf .env .properties .editorconfig .python-version",
    "text": ".txt", "html": ".html .htm .jinja .j2", "xml": ".xml .svg",
    "worddoc": ".doc .docx .odt .rtf", "sheet": ".xls .xlsx .csv .tsv .ods", "pdf": ".pdf",
    "file_db": ".sql .sqlite .db", "file_terminal": ".sh .bash .ps1 .bat .cmd makefile",
    "file_lock": ".lock poetry.lock uv.lock", "log": ".log", "file_picture": ".png .jpg .jpeg .gif .ico .webp .bmp",
    "file_container": "dockerfile docker-compose.yml docker-compose.yaml compose.yml compose.yaml .dockerignore",
    "file_branch": ".gitignore .gitattributes .gitmodules", "notebook": ".ipynb",
}
for name in ("db", "terminal", "lock", "picture", "container", "branch"):
    ICONS[f"file_{name}"] = on_page(name)


PY = "/icons/com/jetbrains/pythonCore/python/expui"
_both = lambda sub, names: {f"{pre}{sub}/{n}.svg": icon for pre in ("/", "/expui/") for n, icon in names.items()}

MAPPING = {
    **_both("nodes", {n: n for n in ("folder", "module", "sourceRoot", "testRoot", "resourcesRoot", "excludeRoot",
                                    "package", "class", "field", "method", "function", "variable", "parameter", "property")}),
    **_both("fileTypes", {"text": "text", "unknown": "unknown", "any_type": "unknown", "json": "json", "yaml": "yaml",
                          "html": "html", "xml": "xml", "config": "config"}),
    **_both("run", {"run": "run", "debug": "debug", "stop": "stop", "rerun": "restart", "restart": "restart"}),
    **_both("general", {"add": "add", "remove": "remove", "search": "search", "settings": "settings", "gearPlain": "settings",
                        "error": "error", "warning": "warning", "information": "information", "inspectionsOK": "ok"}),
    **_both("vcs", {"branch": "branch", "commit": "commit", "push": "push", "update": "update", "merge": "merge"}),
    **_both("actions", {"execute": "run", "startDebugger": "debug", "suspend": "suspend", "resume": "run",
                        "rerun": "restart", "restart": "restart", "search": "search", "find": "search"}),
    **_both("toolwindows", {"project": "project", "structure": "structure", "commit": "commit", "vcs": "branch",
                            "run": "run", "debug": "debug", "problems": "warning", "notifications": "bell",
                            "services": "monitor", "todo": "todo", "bookmarks": "bookmark"}),
    **_both("windows", {"close": "win_close", "closeActive": "win_close", "closeHover": "win_close",
                        "closeInactive": "win_close_off", "minimize": "win_min", "minimizeInactive": "win_min_off",
                        "maximize": "win_max", "maximizeInactive": "win_max_off",
                        "restore": "win_restore", "restoreInactive": "win_restore_off"}),
    "/icons/com/jetbrains/python/parser/expui/python.svg": "python",
    "/icons/expui/markdown.svg": "markdown",
    "/icons/expui/toolwindow/terminal.svg": "terminal",
    f"{PY}/pythonConsole.svg": "pythonConsole", f"{PY}/pythonConsoleToolWindow.svg": "pythonConsole",
    f"{PY}/pythonPackages.svg": "packages", "/icons/com/intellij/python/sdk/ui/expui/pythonPackages.svg": "packages",
}
# new UI tool window stripes load a separate 20 px file next to each 16 px one
MAPPING.update({k[:-4] + "@20x20.svg": v + "@20" for k, v in list(MAPPING.items())
                if "toolwindow" in k or "pythonPackages" in k or "pythonConsoleToolWindow" in k})


def svg(name: str) -> str:
    """Return the full SVG document for an icon name, with an @20 suffix for 20 px."""
    base, _, big = name.partition("@")
    size = 20 if big else 16
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 16 16">'
            f"<defs>{DEFS}</defs>{ICONS[base]}</svg>")
