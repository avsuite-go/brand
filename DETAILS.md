# Technical details

The programs in `source` make the image files.

| File | Function |
| --- | --- |
| `gopher.py` | Draws the mascots. The class `Gopher` has the body and the face. Mixins add the headwear and the object in the paws |
| `logo.py` | Draws the logos. The class `Logo` has the layouts. Each project has a subclass with its mark, names and colors |
| `build.py` | Writes the SVG files of all projects |
| `export.js` | Saves the PNG files that GitHub needs |

## Make the files again

You must have Python 3, Node.js and Playwright with Chromium. Do these steps from the main directory:

1. Install the Python packages: `pip install fonttools brotli`.
2. Get the typeface: `npm pack @fontsource/familjen-grotesk@6.0.0`, and extract the archive. The WOFF2 files are in `package/files`.
3. Write the SVG files: `python3 source/build.py package/files .`
4. Save the PNG files: `node source/export.js .`

The names in the logos of ffmpeg-go come from a different file of the same typeface. Thus the program makes small differences in their shapes.

## Add a project

1. In `gopher.py`, write a mixin for the headwear and a mixin for the object. Make a class from the two mixins and `Gopher`.
2. In `logo.py`, make a subclass of `Logo`. Add it to `PRODUCTS`.
3. Look at the icon with a size of 16 pixels. If it is not clear, make the drawing for `small` simpler.
4. Add the project to the tables in `README.md`.
