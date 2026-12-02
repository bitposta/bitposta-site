"""A wallet's companion image must load from the OTHER project host.

`image_url` is restricted to bitposta.com / btc.saeb.id.ir, which are different
sites. A `Cross-Origin-Resource-Policy: same-origin` on /static/ made the image on
the lookup page fail as a cross-origin resource whenever the page and the image
sat on different hosts of that pair. Static assets are public: they stay
embeddable. Documents and API bodies must not become embeddable.
"""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import create_app


class CrossOriginAssets(unittest.TestCase):
    def setUp(self):
        self.client = create_app({'TESTING': True}).test_client()

    def test_static_assets_are_embeddable_across_the_two_project_hosts(self):
        for path in ('/static/logo.png', '/static/site.css', '/static/site.js'):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.headers['Cross-Origin-Resource-Policy'], 'cross-origin')

    def test_documents_and_api_bodies_stay_same_origin(self):
        self.assertEqual(self.client.get('/healthz').headers['Cross-Origin-Resource-Policy'],
                         'same-origin')
        api = self.client.get('/api/addresses/bc1qcr8te4kr609gcawutmrza0j4xv80jy8z306fyu')
        self.assertEqual(api.headers['Cross-Origin-Resource-Policy'], 'same-origin')

    def test_both_image_hosts_remain_in_the_image_policy(self):
        response = self.client.get('/healthz')
        directives = dict(part.strip().split(' ', 1)
                          for part in response.headers['Content-Security-Policy'].split(';')
                          if ' ' in part.strip())
        self.assertEqual(set(directives['img-src'].split()),
                         {"'self'", 'https://bitposta.com', 'https://btc.saeb.id.ir'})

    def test_operator_key_images_stay_unreachable_even_as_cross_origin_assets(self):
        # These files sit in the static folder but must never be served.
        for name in ('privatekey.png', 'publickey.png'):
            with self.subTest(name=name):
                self.assertEqual(self.client.get('/static/' + name).status_code, 404)
