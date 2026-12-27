"""The gopher mascots. Each figure is new artwork, after the Go gopher by Renee French (CC BY 4.0).

Gopher draws the animal. A product adds a mixin for the head and a mixin for the paws.
"""
from abc import ABC, abstractmethod

INK, FUR, SAND, YELLOW, PINK, WHITE = "#2a1145", "#90D8F7", "#f3cfa6", "#ffc61a", "#ff6b9d", "#ffffff"
CREDIT = "<metadata>Gopher based on the Go gopher by Renee French, CC BY 4.0</metadata>"


def shape(d, fill, width=9):
    """Return a filled path with an outline. d: path data. fill: color. width: line width."""
    return (f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round" />')


def line(d, color=INK, width=9):
    """Return an open line. d: path data. color: line color. width: line width."""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'


def sparkle(x, y, r, fill, width=0):
    """Return a star with four points. x, y: center. r: radius. fill: color. width: line width, 0 for no outline."""
    k = r * .22
    d = (f"M{x} {y-r}Q{x+k:g} {y-k:g} {x+r} {y}Q{x+k:g} {y+k:g} {x} {y+r}"
         f"Q{x-k:g} {y+k:g} {x-r} {y}Q{x-k:g} {y-k:g} {x} {y-r}Z")
    return shape(d, fill, width) if width else f'<path d="{d}" fill="{fill}"/>'


class Gopher(ABC):
    """The body and the face that all mascots have. The mixins supply the abstract methods."""
    label = ""                          # text for screen readers
    figure_box = (0, 0, 0, 0)           # view box of the full figure
    avatar_box = (0, 0, 0, 0)           # view box of the avatar
    avatar_background = YELLOW

    BODY = ("M207 22C286 18 336 56 342 134C346 190 338 232 346 296C356 376 352 450 306 482C262 510 152 510 108 482"
            "C62 452 60 372 68 298C74 240 68 192 72 138C78 58 130 26 207 22Z")

    @abstractmethod
    def headwear(self, accent):
        """Return what the gopher wears. accent: its main color."""

    @abstractmethod
    def held(self):
        """Return what the gopher holds, with the arms and the paws."""

    def behind_body(self):
        """Return parts between the ears and the body. Usually there are none."""
        return ""

    def eye(self, cx, cy, px, py):
        """Return an eye. cx, cy: center. px, py: offset of the pupil from the center."""
        return (f'<ellipse cx="{cx}" cy="{cy}" rx="49" ry="50" fill="{WHITE}" stroke="{INK}" stroke-width="8"/>'
                f'<ellipse cx="{cx+px}" cy="{cy+py}" rx="16" ry="18" fill="{INK}"/>'
                f'<ellipse cx="{cx+px+6}" cy="{cy+py-6}" rx="5" ry="5.5" fill="{WHITE}"/>')

    def face(self):
        """Return the eyes, the teeth, the muzzle and the nose."""
        return (self.eye(148, 116, 20, 14) + self.eye(268, 112, 16, 16)
                + shape("M190 190L188 220C188 230 209 230 209 220V192Z", WHITE, 7)
                + shape("M209 192V220C209 230 231 229 230 219L228 188Z", WHITE, 7)
                + shape("M208 164C184 162 164 172 166 187C168 203 192 200 209 194C227 200 252 201 253 184C254 169 232 162 208 164Z", SAND, 7)
                + f'<ellipse cx="209" cy="159" rx="22" ry="14" fill="{INK}"/>')

    def ears(self):
        """Return the ears. The body covers their inner halves."""
        def ear(x, y, dx):
            return (f'<circle cx="{x}" cy="{y}" r="33" fill="{FUR}" stroke="{INK}" stroke-width="9"/>'
                    f'<circle cx="{x+dx}" cy="{y-6}" r="15" fill="{INK}"/>')
        return ear(74, 50, -8) + ear(339, 44, 8)

    def feet(self):
        """Return the feet."""
        return (shape("M112 470C80 478 60 502 76 516C92 528 122 514 142 494Z", SAND)
                + shape("M300 472C334 478 354 502 338 516C322 528 290 514 272 494Z", SAND))

    def left_paw(self):
        """Return the left arm and paw, from the point of view of the reader."""
        return (line("M72 300C78 340 98 360 128 366")
                + shape("M122 346C146 340 170 350 170 366C170 382 146 390 120 384C108 378 108 352 122 346Z", SAND, 8)
                + line("M150 366H168", width=6))

    def bust(self, accent):
        """Return the head and the shoulders. accent: main color of the headwear."""
        return self.ears() + self.behind_body() + shape(self.BODY, FUR) + self.headwear(accent) + self.face()

    def figure(self):
        """Return the body of the full drawing, without the svg element."""
        return self.feet() + self.bust(self.accent) + self.held()

    def svg(self, attributes=""):
        """Return the full drawing as an SVG file. attributes: more attributes for the svg element."""
        box = " ".join(map(str, self.figure_box))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" role="img" aria-label="{self.label}" {attributes}>'
                f'{CREDIT}{self.figure()}</svg>')

    def avatar(self):
        """Return the square profile picture as an SVG file."""
        x, y, w, h = self.avatar_box
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" role="img" aria-label="Gopher avatar" >{CREDIT}'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{self.avatar_background}"/>{self.bust(WHITE)}</svg>')


class Headphones:
    """Mixin: headphones on the head."""
    BAND = "M66 126C66 34 132 6 207 6C284 6 346 32 348 122"

    def behind_body(self):
        """Return a dark area that closes the gap below the band."""
        return f'<path d="{self.BAND}" fill="{INK}"/>'

    def headwear(self, accent):
        """Return the band and the two cups. accent: their color."""
        return (line(self.BAND, INK, 30) + line(self.BAND, accent, 13)
                + shape("M52 92H72Q84 92 84 104V166Q84 178 72 178H60Q38 178 38 156V108Q38 92 52 92Z", accent)
                + shape("M362 88H342Q330 88 330 100V162Q330 174 342 174H354Q376 174 376 152V104Q376 88 362 88Z", accent))


class PlayButton:
    """Mixin: a play button in both paws."""

    def held(self):
        """Return the play button and the arms."""
        d = "M150 292L290 366L150 440Z"
        def triangle(color, width):
            return f'<path d="{d}" fill="{YELLOW}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>'
        return (triangle(INK, 30) + triangle(YELLOW, 12) + line("M344 296C342 316 322 326 288 326") + self.left_paw()
                + shape("M290 306C266 300 240 306 238 322C236 338 262 348 288 344C300 340 302 312 290 306Z", SAND, 8)
                + line("M241 324H258", width=6))


class TopHat:
    """Mixin: the hat of a stage magician."""

    def headwear(self, accent):
        """Return the hat. accent: color of its band."""
        return ('<g transform="rotate(-5 207 30)">'
                + f'<path d="M136 46L126 -88Q207 -112 288 -88L278 46Z" fill="{INK}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
                + f'<path d="M136 20L133 -14Q207 2 281 -14L278 20Q207 36 136 20Z" fill="{accent}"/>'
                + line("M148 -72L152 -34", "#6b4a95", 9)
                + f'<path d="M92 26Q207 62 322 26Q330 46 300 54Q207 76 114 54Q84 46 92 26Z" fill="{INK}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
                + '</g>')


class PictureAndWand:
    """Mixin: a picture in one paw and a magic wand in the other."""

    def held(self):
        """Return the picture, the wand and the arms."""
        picture = ('<g transform="rotate(-5 200 380)">'
                   + f'<rect x="122" y="304" width="160" height="138" rx="12" fill="{WHITE}" stroke="{INK}" stroke-width="9"/>'
                   + f'<rect x="140" y="322" width="124" height="102" rx="4" fill="{PINK}"/>'
                   + f'<circle cx="236" cy="350" r="13" fill="{YELLOW}"/>'
                   + f'<path d="M140 420V398L176 356L206 392L222 376L264 418V420Q264 424 260 424H144Q140 424 140 420Z" fill="{INK}"/></g>')
        wand = line("M296 356L392 226", INK, 24) + line("M298 353L374 250", INK, 10) + line("M378 245L390 229", WHITE, 9)
        return (picture + self.left_paw() + line("M345 292C350 318 346 326 334 330") + wand
                + shape("M334 306C314 298 292 308 292 324C292 340 314 350 332 344C346 338 346 312 334 306Z", SAND, 8)
                + line("M296 326H313", width=6)
                + sparkle(404, 206, 34, YELLOW, 8) + sparkle(446, 262, 13, PINK) + sparkle(380, 152, 11, PINK))


class MediaGopher(Headphones, PlayButton, Gopher):
    """The mascot of ffmpeg-go."""
    label, accent = "Gopher with headphones that holds a play button", YELLOW
    figure_box, avatar_box = (-1, -20, 414, 552), (-28, -84, 470, 470)


class MagicGopher(TopHat, PictureAndWand, Gopher):
    """The mascot of PictureMagic."""
    label, accent = "Gopher with the hat of a magician that holds a picture and a magic wand", PINK
    figure_box, avatar_box, avatar_background = (28, -116, 440, 648), (-43, -140, 500, 500), PINK
