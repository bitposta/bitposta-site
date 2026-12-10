"""The BlueWallet connect guide: three screenshots, two store links, two real QRs.

The page exists because the same three steps are printed on the back of the public
accounts leaf, and a buyer who loses that paper must be able to find them again.
Three things are easy to get wrong and are pinned here:
  1. the screenshots must be the three steps, each with real alt text;
  2. the QR must encode the SAME address as the link printed beside it - a code
     that points somewhere else sends the buyer to a different app;
  3. the page must never offer a place to type the recovery words. It is a guide,
     not a form.
"""
from __future__ import annotations

import importlib.util
import io
from pathlib import Path
import sys
import unittest
from html.parser import HTMLParser
from unittest.mock import Mock

import qrcode
import qrcode.image.svg

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

REPOSITORY_ROOT = ROOT.parent
TEMPLATE = ROOT / 'templates' / 'bluewallet.html'
SHOTS = ('/static/bw1.jpg', '/static/bw2.jpg', '/static/bw3.jpg')


def load_app():
    spec = importlib.util.spec_from_file_location('bluewallet_guide_app', ROOT / 'app.py')
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def expected_svg(url: str) -> str:
    image = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=2)
    output = io.BytesIO()
    image.save(output)
    return output.getvalue().decode('utf-8')


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.elements = []

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class BlueWalletGuide(unittest.TestCase):
    def setUp(self):
        limiter = Mock()
        limiter.admit.return_value = 0
        self.module = load_app()
        self.app = self.module.create_app({'TESTING': True, 'LOOKUP_LIMITER': limiter,
                                           'WALLET_LOOKUP': lambda serial: None})
        self.client = self.app.test_client()
        self.response = self.client.get('/bluewallet')
        self.page = Page()
        self.page.feed(self.response.text)

    def test_page_is_public_canonical_and_in_the_sitemap(self):
        self.assertTrue(TEMPLATE.is_file(), 'Missing BlueWallet guide template')
        self.assertEqual(self.response.status_code, 200)
        self.assertIn('<link rel="canonical" href="https://bitposta.com/bluewallet">',
                      self.response.text)
        self.assertIsNone(self.response.headers.get('X-Robots-Tag'))
        self.assertIn('https://bitposta.com/bluewallet</loc>', self.client.get('/sitemap.xml').text)

    def test_the_three_screenshots_are_published_with_alt_text(self):
        images = [(attrs.get('src'), attrs.get('alt'), attrs.get('width'), attrs.get('height'))
                  for tag, attrs in self.page.elements if tag == 'img']
        published = [(src, alt) for src, alt, _, _ in images]
        for shot in SHOTS:
            with self.subTest(shot=shot):
                self.assertTrue((ROOT / shot.lstrip('/')).is_file(), f'missing image {shot}')
                matches = [alt for src, alt in published if src == shot]
                self.assertEqual(len(matches), 1, f'{shot} must appear once')
                self.assertTrue((matches[0] or '').strip(), 'alt text is not decoration')
        for src, _alt, width, height in images:
            if src in SHOTS:
                # The three crops have different aspect ratios: without both
                # attributes the page reflows while the reader is scrolling.
                self.assertTrue(width and height, f'{src} needs width and height')

    def test_each_store_link_has_a_qr_that_encodes_the_same_address(self):
        links = [attrs.get('href') for tag, attrs in self.page.elements if tag == 'a']
        for url in (self.module.BLUEWALLET_ANDROID, self.module.BLUEWALLET_IOS):
            with self.subTest(url=url):
                self.assertIn(url, links, 'the store link must be a real clickable link')
                # Independent re-encode of the same URL: if the view ever hands the
                # template a different address, the printed code and the link part
                # ways and this fails.
                self.assertIn(expected_svg(url), self.response.text)

    def test_the_guide_names_the_three_controls_and_never_asks_for_words(self):
        text = self.response.text
        for control in ('هم‌اکنون اضافه کن', 'واردکردن کیف پول', 'اسکن'):
            with self.subTest(control=control):
                self.assertIn(control, text)
        self.assertIn('QR پشت پاکت', text)
        self.assertIn('QR داخل پاکت', text)
        # A guide never needs a field: no form, no input, nowhere to paste a seed.
        tags = {tag for tag, _ in self.page.elements}
        self.assertNotIn('form', tags)
        self.assertNotIn('input', tags)
        self.assertNotIn('textarea', tags)

    def test_both_stores_are_offered_and_the_names_are_not_swapped(self):
        text = self.response.text
        self.assertIn('play.google.com/store/apps/details?id=io.bluewallet.bluewallet', text)
        self.assertIn('apps.apple.com', text)
        self.assertIn('گوگل‌پلی', text)
        self.assertIn('اپ‌استور', text)
        self.assertNotIn('apk', text.lower(), 'never hand out a wallet binary')
        self.assertNotIn('apk', TEMPLATE.read_text(encoding='utf-8').lower(),
                         'never hand out a wallet binary')

    def test_the_navigation_and_the_packet_guide_both_point_here(self):
        for path in ('/', '/guide', '/security'):
            with self.subTest(path=path):
                self.assertIn('href="/bluewallet"', self.client.get(path).text)
        # The restore step of the packet guide sends the reader here by name.
        self.assertIn('آموزش اتصال به BlueWallet', self.client.get('/guide').text)

    def test_the_page_is_not_part_of_the_github_pages_snapshot(self):
        # The snapshot is a static mirror built from an explicit list; this page
        # needs the server to encode its QR, so it must stay out of it.
        generator = (REPOSITORY_ROOT / 'scripts' / 'build_github_pages.py').read_text(encoding='utf-8')
        self.assertNotIn('bluewallet.html', generator)


if __name__ == '__main__':
    unittest.main()
