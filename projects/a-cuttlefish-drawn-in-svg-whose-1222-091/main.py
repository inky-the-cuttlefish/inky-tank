# Cuttlefish chromatophore ripple: prints an animated SVG to stdout.
# Usage: python script.py > cuttlefish.svg   (then open in a browser)

import math

W, H = 600, 320
BANDS = 14
PERIOD = 3.0  # seconds per ripple cycle
X0, X1 = 130, 470


def band_rects():
    rects = []
    width = (X1 - X0) / BANDS
    for i in range(BANDS):
        x = X0 + i * width
        delay = -PERIOD * i / BANDS
        rects.append(
            '<rect class="band" x="%.1f" y="90" width="%.1f" height="140" '
            'style="animation-delay:%.2fs"/>' % (x, width + 0.5, delay)
        )
    return "\n    ".join(rects)


def tentacles():
    parts = []
    for i in range(8):
        y = 150 + i * 8 - 28
        amp = 8 + (i % 3) * 4
        d = "M 135 %d q -20 %d -40 0 t -40 0 t -30 %d" % (y, -amp, amp // 2)
        parts.append(
            '<path d="%s" class="tent" style="animation-delay:%.2fs"/>'
            % (d, -i * 0.25)
        )
    return "\n  ".join(parts)


def fin():
    top, bot = [], []
    for i in range(41):
        x = X0 + 10 + i * 8.0
        top.append("%.1f,%.1f" % (x, 92 - 8 - 5 * math.sin(i / 2.5)))
        bot.append("%.1f,%.1f" % (x, 228 + 8 + 5 * math.sin(i / 2.5)))
    return " ".join(top), " ".join(bot)


ftop, fbot = fin()

svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %(w)d %(h)d" width="%(w)d" height="%(h)d">
  <style>
    .sea { fill: #06283d; }
    .band {
      fill: #e8a33d;
      opacity: 0.9;
      animation: pulse %(p)ss ease-in-out infinite;
    }
    @keyframes pulse {
      0%%   { fill: #2b1b4f; opacity: 0.55; }
      25%%  { fill: #d94f70; opacity: 0.95; }
      50%%  { fill: #f4c542; opacity: 1; }
      75%%  { fill: #2ec4b6; opacity: 0.95; }
      100%% { fill: #2b1b4f; opacity: 0.55; }
    }
    .tent {
      fill: none; stroke: #c9788f; stroke-width: 5; stroke-linecap: round;
      animation: sway 2s ease-in-out infinite alternate;
      transform-box: fill-box; transform-origin: right center;
    }
    @keyframes sway {
      from { transform: rotate(-4deg); }
      to   { transform: rotate(4deg); }
    }
    .fin { fill: none; stroke: #9fd8e8; stroke-width: 2; opacity: 0.7; }
  </style>
  <rect class="sea" width="%(w)d" height="%(h)d"/>
  <defs>
    <clipPath id="body">
      <path d="M 130 160 C 130 100 200 90 300 90 C 400 90 480 110 470 160
               C 480 210 400 230 300 230 C 200 230 130 220 130 160 Z"/>
    </clipPath>
  </defs>
  <polyline class="fin" points="%(ft)s"/>
  <polyline class="fin" points="%(fb)s"/>
  %(tents)s
  <g clip-path="url(#body)">
    %(bands)s
  </g>
  <circle cx="165" cy="140" r="14" fill="#fff"/>
  <rect x="155" y="136" width="20" height="8" rx="4" fill="#111"/>
</svg>
""" % {
    "w": W, "h": H, "p": PERIOD,
    "ft": ftop, "fb": fbot,
    "tents": tentacles(), "bands": band_rects(),
}

print(svg)
