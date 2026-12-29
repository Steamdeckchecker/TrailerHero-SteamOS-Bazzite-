import logging, sys, tempfile, types, unittest, re
from pathlib import Path
from unittest.mock import patch
with patch.dict(sys.modules, decky=types.SimpleNamespace(logger=logging.getLogger('test'))):
    import main

class Backend(unittest.IsolatedAsyncioTestCase):
    async def test_server(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(main.decky,'DECKY_PLUGIN_SETTINGS_DIR',temp,create=True):
            plugin=main.Plugin()
            try:
                await plugin._main()
                self.assertEqual(plugin._media_server.server_address[0],'127.0.0.1')
                self.assertTrue(plugin._media_thread.is_alive())
            finally:
                await plugin._unload()
            self.assertIsNone(plugin._media_server)

    def test_bindings(self):
        names=re.findall(r'callable\("([^"]+)"\)',Path('dist/index.js').read_text())
        self.assertTrue(names)
        for name in names:
            self.assertTrue(callable(getattr(main.Plugin,name,None)),name)

    async def test_store_fallback(self):
        plugin=main.Plugin()
        movie={'id':42,'hls_h264':'https://example.org/a.m3u8','extra':'unneeded'}
        with patch.object(plugin,'_fetch_appdetails',return_value={'730':{'data':{'movies':[movie]}}}):
            self.assertEqual(await plugin.get_steam_movies(730),[{'id':42,'hls_h264':movie['hls_h264']}])
            self.assertEqual(await plugin.get_steam_movies(570),[])
            with self.assertRaises(ValueError):
                await plugin.get_steam_movies(0)
