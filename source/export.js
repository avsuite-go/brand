// Saves the PNG files that GitHub needs. Usage: node export.js OUTPUT_DIRECTORY
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const SIZES = { 'gopher-avatar': [1024, 1024], 'social-image': [1280, 640] };

/**
 * Save one SVG file as a PNG file with the same name.
 * @param {import('playwright').Browser} browser
 * @param {string} file Path of the SVG file.
 * @param {number[]} size Width and height in pixels.
 */
async function save(browser, file, [width, height]) {
  const page = await browser.newPage({ viewport: { width, height } });
  await page.setContent(`<style>body{margin:0}body>svg{display:block;width:100vw;height:100vh}</style>${fs.readFileSync(file, 'utf8')}`);
  await page.screenshot({ path: file.replace(/svg$/, 'png') });
  await page.close();
}

(async () => {
  const output = process.argv[2];
  const browser = await chromium.launch();
  for (const product of fs.readdirSync(output, { withFileTypes: true }).filter((entry) => entry.isDirectory())) {
    for (const [name, size] of Object.entries(SIZES)) {
      const file = path.join(output, product.name, `${name}.svg`);
      if (fs.existsSync(file)) await save(browser, file, size);
    }
  }
  await browser.close();
})();
