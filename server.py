#!/usr/bin/env python3
"""Serves this folder and proxies map tiles + heat imagery so the browser only talks to localhost."""
import http.server, urllib.request, urllib.parse, re, sys, json

HEAT_ID = 'https://server4.tplgis.org/arcgis4/rest/services/NATIONAL/uhi_city_severity_2022/ImageServer/identify'
HEAT = 'https://server4.tplgis.org/arcgis4/rest/services/NATIONAL/uhi_city_severity_2022/ImageServer/exportImage'
TREES = 'https://imagery.geoplatform.gov/iipp/rest/services/Vegetation/USFS_EDW_NLCD_TCC_CONUS/ImageServer/exportImage'
TILE = 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}'

# Tree canopy percent (1-100) -> light green (sparse) to dark green (dense)
_LO, _HI = (229, 245, 224), (0, 68, 27)
TREE_RULE = json.dumps({'rasterFunction': 'Colormap', 'rasterFunctionArguments': {'Colormap':
    [[v] + [round(_LO[k] + (_HI[k] - _LO[k]) * v / 100) for k in range(3)] for v in range(1, 101)]}}, separators=(',', ':'))

class H(http.server.SimpleHTTPRequestHandler):
    def _proxy(self, url, data=None):
        try:
            req = urllib.request.Request(url, data=data, headers={'User-Agent': 'census-demo-proxy'})
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read(); ctype = r.headers.get('Content-Type', 'image/png')
            self.send_response(200); self.send_header('Content-Type', ctype)
            self.send_header('Cache-Control', 'max-age=3600'); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body)
        except Exception as e:
            self.send_error(502, str(e)[:100])
    def do_GET(self):
        p = urllib.parse.urlparse(self.path)
        if p.path == '/proxy/heat/identify':
            return self._proxy(HEAT_ID + '?' + p.query)
        if p.path == '/proxy/heat':
            return self._proxy(HEAT + '?' + p.query)
        if p.path == '/proxy/trees':
            # the long colormap is too big for a GET (the host's firewall rejects it), so POST it
            q = dict(urllib.parse.parse_qsl(p.query)); q['renderingRule'] = TREE_RULE
            return self._proxy(TREES, data=urllib.parse.urlencode(q).encode())
        m = re.fullmatch(r'/proxy/base/(\d+)/(\d+)/(\d+)\.png', p.path)
        if m:
            z, x, y = m.groups()
            return self._proxy(TILE.replace('{z}', z).replace('{x}', x).replace('{y}', y))
        return super().do_GET()

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
    print(f'Open http://127.0.0.1:{port}/medford.html'); http.server.ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
