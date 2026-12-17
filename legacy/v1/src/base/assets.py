"""Download the CC0 Blender assets used by the campus generator."""
import hashlib
import json
import time
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent / 'assets'
PLANTS = ('tree_small_02', 'island_tree_02', 'shrub_01', 'shrub_03', 'fir_sapling_medium')
PAVING = ('brick_wall_08', 'grass_ground', 'concrete_pavement', 'asphalt_02')
SKY = 'kloofendal_48d_partly_cloudy_puresky'


def fetch(url):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or parsed.hostname not in {'api.polyhaven.com', 'dl.polyhaven.org'}:
        raise ValueError(f'Unexpected asset URL {url}')
    for attempt in range(4):
        try:
            with urlopen(Request(url, headers={'User-Agent': 'NEU-Hunnan-3D/1.0'}), timeout=120) as r:
                return r.read()
        except OSError:
            if attempt == 3:
                raise
            time.sleep(2**attempt)


def files(name, data):
    if name in PLANTS:
        src = data['blend']['1k']['blend']
        return {name+'.blend': src, **src.get('include', {})}
    if name == SKY:
        return {'sky.hdr': data['hdri']['4k']['hdr']}
    return {name+'.jpg': data['Diffuse']['2k']['jpg'],
            name+'_h.jpg': data['Displacement']['2k']['jpg']}


def matches(blob, entry):
    return (len(blob) == entry['size'] and
            hashlib.md5(blob, usedforsecurity=False).hexdigest() == entry['md5'])


def download():
    for name in (*PLANTS, *PAVING, SKY):
        entries = files(name, json.loads(fetch('https://api.polyhaven.com/files/'+name)))
        for relative, entry in entries.items():
            file = (ROOT / relative).resolve()
            if ROOT.resolve() not in file.parents:
                raise ValueError('Invalid asset path')
            if file.is_file() and matches(file.read_bytes(), entry):
                continue
            data = fetch(entry['url'])
            if not matches(data, entry):
                raise ValueError(f'Size or digest mismatch for {file.name}')
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(data)
        print(name, flush=True)


if __name__ == '__main__':
    download()
