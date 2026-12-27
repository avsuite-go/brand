"""The logos: a mark for each product, and the layouts that all products have."""
from abc import ABC, abstractmethod

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

from gopher import CREDIT, INK, PINK, WHITE, YELLOW, MagicGopher, MediaGopher, sparkle


class Outliner:
    """Changes text to shapes, so that a logo does not need the installed typeface."""

    def __init__(self, fonts):
        """fonts: the fonts by weight, as fontTools TTFont objects."""
        self.fonts = fonts

    def outline(self, text, size, weight, baseline):
        """Return the path data and the bounds of a text.

        text: the text. size: em size. weight: key of a font. baseline: y position of the baseline.
        """
        font = self.fonts[weight]
        glyphs, names, scale = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
        path = SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        bounds, x = BoundsPen(glyphs), 0
        for character in text:
            glyph = glyphs[names[ord(character)]]
            for pen in (path, bounds):
                glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x * scale, baseline)))
            x += glyph.width
        return path.getCommands(), bounds.bounds


class Logo(ABC):
    """The logo of one product. A subclass supplies the mark, the names and the colors."""
    name = slogan = ""
    accent = background = ""            # background: color of the link preview
    slogan_size = 46
    mascot = None
    width, height, gap = 104, 96, 20    # size of the mark, and the space before the name

    def __init__(self, outliner):
        """outliner: the Outliner that makes the text."""
        self.outliner = outliner

    @abstractmethod
    def mark(self, color, accent, small=False):
        """Return the mark, without the svg element.

        color: main color. accent: second color. small: use the drawing for 32 pixels or less.
        """

    def logo(self, color, accent, attributes=""):
        """Return the mark with the name as an SVG file. color, accent: as in mark(). attributes: for the svg element."""
        path, (x0, y0, x1, y1) = self.outliner.outline(self.name, 92, 700, 80)
        dx, top, bottom = self.width + self.gap - x0, min(0, y0), max(self.height, y1)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top:.2f} {x1 + dx:.2f} {bottom - top:.2f}" role="img" aria-label="{self.name}" {attributes}>'
                f'{self.mark(color, accent)}<path transform="translate({dx:.2f} 0)" fill="{color}" d="{path}"/></svg>')

    def icon(self, small=False):
        """Return the mark on a square as an SVG file. small: as in mark()."""
        side, scale = (128, 1.0) if small else (152, .92)
        x, y = (side - self.width * scale) / 2, (side - self.height * scale) / 2
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}" role="img" aria-label="{self.name} icon" >'
                f'<rect width="{side}" height="{side}" fill="{INK}"/><g transform="translate({x:.2f} {y:.2f}) scale({scale})">'
                f'{self.mark(WHITE, self.accent, small)}</g></svg>')

    def social(self):
        """Return the link preview of 1280 by 640 pixels as an SVG file."""
        path, _ = self.outliner.outline(self.slogan, self.slogan_size, 500, 46)
        figure = self.mascot.svg('x="84" y="56" width="396" height="528"')
        logo = self.logo(WHITE, self.accent, 'x="560" y="190" width="620" height="112"')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" role="img" aria-label="{self.name}: {self.slogan}" >'
                f'{CREDIT}<rect width="1280" height="640" fill="{self.background}"/>{figure}{logo}'
                f'<path transform="translate(562 342)" fill="#fff" d="{path}"/></svg>')

    def files(self):
        """Return all SVG files of the product, by name."""
        return {
            "logo-light": self.logo(INK, self.light_accent), "logo-dark": self.logo(WHITE, self.accent),
            "logo-black": self.logo("#000000", "#000000"), "logo-white": self.logo(WHITE, WHITE),
            "icon": self.icon(), "icon-small": self.icon(small=True),
            "gopher": self.mascot.svg(), "gopher-avatar": self.mascot.avatar(), "social-image": self.social(),
        }


class MediaLogo(Logo):
    """ffmpeg-go: two letters f with one crossbar, which ends as a play arrow."""
    name, slogan = "ffmpeg-go", "A pure Go port of FFmpeg"
    # Yellow is not clear on a white background, so the arrow has the main color there.
    accent, light_accent, background, mascot = YELLOW, INK, "#4a2380", MediaGopher()

    def mark(self, color, accent, small=False):
        """Return the mark. The parameters are those of Logo.mark."""
        return (f'<g fill="none" stroke="{color}" stroke-width="{15 if small else 13}"><path d="M19 96V31Q19 6.5 41 6.5H46"/>'
                f'<path d="M53 96V31Q53 6.5 75 6.5H84"/><path d="M0 49H76"/></g><path fill="{accent}" d="M72 28L104 49L72 70Z"/>')


class MagicLogo(Logo):
    """PictureMagic: a picture frame with a sparkle instead of one corner."""
    name, slogan = "PictureMagic", "A pure Go port of ImageMagick"
    accent, light_accent, background, mascot = PINK, "#d6246a", "#7d1d56", MagicGopher()

    def mark(self, color, accent, small=False):
        """Return the mark. The parameters are those of Logo.mark."""
        frame = "M50 14.5H18Q6.5 14.5 6.5 26V78Q6.5 89.5 18 89.5H76Q87.5 89.5 87.5 78V52"
        hills = "M20 78L41 46L60 78Z" if small else "M21 77L39 47L51 65L59 55L74 77Z"
        return (f'<path fill="none" stroke="{color}" stroke-width="{15 if small else 13}" d="{frame}"/>'
                f'<path fill="{color}" d="{hills}"/>{sparkle(80, 22, 26 if small else 24, accent)}')


PRODUCTS = {"ffmpeg-go": MediaLogo, "picturemagic": MagicLogo}
