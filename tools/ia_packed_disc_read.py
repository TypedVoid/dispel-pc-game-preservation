#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ia_packed_disc_read.py — file names on disc images that sit INSIDE a ZIP / RAR / 7z file of an Internet Archive item.

The site's own listing of such an archive ends at the image's name, so a sweep over listings (ia_listing_triage.py) counts the
disc as read although nobody has seen its files. The site can also stream one member of an archive; this script reads the
start of that stream (usually 5-40 MB), takes the ISO 9660 / Joliet volume apart and stops. Of a 7z file the site's listing may leave
the image out altogether, so there the script reads the archive's own header and unpacks the image itself (ia_7z_members.py).

  python ia_packed_disc_read.py <item>                       every packed image of the item: volume, number of files, matches
  python ia_packed_disc_read.py <item> <archive>             one archive only
  python ia_packed_disc_read.py <item> <archive> --all       print every path with date and size, and the names of folders not reached
  python ia_packed_disc_read.py <item> --grep "demo|setup"   other search words (default: the names of the batch)

A DVD that has only a UDF volume is read too, as far as its directory lies in the first 64 MB (added 2026-12-27).
A disc has two directories, one with long names and one with DOS names; when the first lies at the end of the disc, the second is
taken (added 2026-12-27; before that day such a disc gave no names, or only a few).
What it cannot read: Macintosh (HFS) volumes, images whose directory lies more than 64 MB into the disc (many DVDs),
and images that stand behind more than 200 MB of other data in a solid 7z file. For ZIP and RAR it warns when the packed file is much
larger than its listed members.
Keep it to one or two copies at a time: every image is unpacked on the Internet Archive's side.
Stdlib only. Written 2026-12-22 after our sweeps turned out to have skipped such discs (IA-PACKED-2612)."""
import argparse, html, json, lzma, os, re, sys, time, urllib.error, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia_7z_members as Z
import ia_listing_triage as T
import udf_tree_walk as U
from iso_tree_walk import Disc, geometry, walk

UA = {'User-Agent': 'dispel-preservation/1.0 (lost-media research)'}
MB = 1 << 20
FAR = 64 * MB          # give up when the directory lies deeper in the image than this
AHEAD = 200 * MB       # and when a solid 7z file has more than this in front of the image
ROW = re.compile(r'<tr><td>(?:<a href="([^"]*)">)?([^<]+)(?:</a>)?<td>.*?<td>([^<]*)<td id="size">(\d*)</tr>')
ARCHIVE = re.compile(r'\.(zip|rar|7z)$', re.I)
IMAGE = re.compile(r'\.(iso|bin|img|mdf|nrg|cdi|raw|image|bwi|b5i|b6i|ccd|dat|udf)$', re.I)


def get(url, headers=None, timeout=60):
    for attempt in (0, 1):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=dict(UA, **(headers or {}))), timeout=timeout)
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404) or attempt:
                raise
        except OSError:
            if attempt:
                raise
        time.sleep(4)


class Part(Disc):
    """The part of the image fetched so far; reading past its end returns nothing instead of asking the server again."""
    def read(self, lba, nbytes):
        if self.base + (lba + (nbytes + 2047) // 2048) * self.ss > len(self.buf):
            self.extra += 1
            return b''
        return Disc.read(self, lba, nbytes)


def folder_starts(disc, volume, joliet):
    """[(sector, name)] from the volume's path table: says how far into the image the directory reaches."""
    size, lba = int.from_bytes(volume[132:136], 'little'), int.from_bytes(volume[140:144], 'little')
    table, out, i = disc.read(lba, size) if size < 8_000_000 else b'', [], 0
    while i + 8 <= len(table) and table[i]:
        n = table[i]
        out.append((int.from_bytes(table[i + 2:i + 6], 'little'), table[i + 8:i + 8 + n].decode('utf-16-be' if joliet else 'latin-1', 'replace')))
        i += 8 + n + (n & 1)
    return out


def read_udf(buf, fill):
    """The same answer as read_image() for an image that has a UDF volume only; buf grows by fill(n)."""
    def fetch(_, start, n):
        if start + n > FAR:
            raise EOFError
        fill(start + n)
        if len(buf) < start + 1:
            raise EOFError
        return bytes(buf[start:start + n])
    try:
        v = U.Volume(U.Image('stream', fetch, keep=10 ** 6))
        files = v.walk()
    except EOFError:
        return 'UDF only, the directory lies too deep in the image', '', [], []
    except (ValueError, KeyError, IndexError, U.struct.error) as e:
        return 'UDF only, not read: ' + str(e)[:60], '', [], []
    return 'UDF, %.0f MB read' % (len(buf) / MB), v.label, [(name, when, size) for name, when, size in files if not name.endswith('/')], []


def read_image(source, seconds=90, limit=36 * MB):
    """(note, volume name, [(path, date, size)], folders not reached) for one image, read from the start of its stream.
    source: an address, or a function that opens the stream."""
    stream, buf, t0 = source() if callable(source) else get(source), bytearray(), time.time()

    def fill(n):
        while len(buf) < n and time.time() - t0 < seconds:
            try:
                chunk = stream.read(131072)
            except Exception as e:                       # IncompleteRead still carries what did arrive
                buf.extend(getattr(e, 'partial', b'') or b'')
                return
            if not chunk:
                return
            buf.extend(chunk)

    try:
        fill(5 * MB)
        g = geometry(bytes(buf))
        if not g and any(bytes(buf[k * 2048 + 1:k * 2048 + 4]) == b'NSR' for k in range(16, 32)):
            return read_udf(buf, fill)
        if not g:                                        # a disc for Macintosh and PC starts with 'ER' too, but has a volume
            return 'Macintosh disc, not read' if bytes(buf[:2]) == b'ER' else 'no ISO 9660 volume in the first %.0f MB' % (len(buf) / MB), '', [], []
        disc, plain, joliet = Part(source, bytes(buf), *g), None, None
        for k in range(16, 40):
            v = disc.read(k, 2048)
            if v[1:6] != b'CD001' or v[0] == 255:
                break
            if v[0] == 1 and plain is None:
                plain = v
            elif v[0] == 2 and v[88:91] in (b'%/@', b'%/C', b'%/E'):
                joliet = v
        end = lambda v: g[1] + (int.from_bytes(v[140:144], 'little') + int.from_bytes(v[132:136], 'little') // 2048 + 2) * g[0]
        best = None                                      # one tree may lie at the end of the disc and the other at its start
        for volume, is_joliet in ((joliet, True), (plain, False)):
            if volume is None or end(volume) > FAR:
                continue
            fill(end(volume))
            folders = folder_starts(Part(source, bytes(buf), *g), volume, is_joliet)
            if not folders:
                continue
            stops = [g[1] + (s + 6) * g[0] for s, _ in folders]
            fill(max([s for s in stops if s <= max(limit, end(volume) + 4 * MB)] or [0]))
            files = walk(Part(source, bytes(buf), *g), volume[156:190], joliet=is_joliet)
            missing = [name for (s, name), stop in zip(folders, stops) if stop > len(buf)]
            name = volume[40:72].decode('utf-16-be' if is_joliet else 'latin-1', 'replace').strip('\0 ')
            if best is None or len(missing) < len(best[3]):
                best = ('%.0f MB read' % (len(buf) / MB), name, files, missing)
            if not missing:
                break
        return best or ('the directory lies too deep in the image (a DVD?)', '', [], [])
    finally:
        stream.close()


def is_image(name, size):
    return size > 12e6 and bool(IMAGE.search(name) or ('.' not in name.split('/')[-1] and size > 100e6))


def packed_images(item, archive):
    """[(name, size, source)] of the disc images in one archive; source is an address or, for a 7z file, a function that opens the member."""
    base = 'https://archive.org/download/%s/%s' % (urllib.parse.quote(item), urllib.parse.quote(archive))
    if archive.lower().endswith('.7z'):
        try:
            a = Z.open_archive(base)
        except (OSError, ValueError, IndexError, lzma.LZMAError) as e:
            print('  ! the 7z header is not readable (%s) - falling back on the site\'s listing' % e)
        else:
            out = [(name, size, lambda name=name: a.open(name)) for name, size, _ in a.members if is_image(name, size)]
            for name, size, _ in out:
                if a.before(name) > AHEAD:
                    print('  ! %s stands behind %.0f MB of other data and is not read' % (name, a.before(name) / 1e6))
            return [x for x in out if a.before(x[0]) <= AHEAD]
    page = get(base + '/').read().decode('utf-8', 'replace')
    rows = [(href, html.unescape(name), int(size or 0)) for href, name, _, size in ROW.findall(page)]
    total = get(base, {'Range': 'bytes=0-0'}).headers.get('Content-Range', '/0').rsplit('/', 1)[-1]
    listed = sum(size for _, _, size in rows)
    if total.isdigit() and int(total) > 20e6 and int(total) > 1.3 * listed:
        print('  ! the archive has %.0f MB but its listing shows only %.1f MB - the image may be left out' % (int(total) / 1e6, listed / 1e6))
    out = []
    for href, name, size in rows:
        if is_image(name, size):
            out.append((name, size, 'https:' + html.unescape(href) if href.startswith('//') else base + '/' + urllib.parse.quote(name)))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('item')
    p.add_argument('archive', nargs='?')
    p.add_argument('--grep', help='regular expression for paths (default: the names of the batch)')
    p.add_argument('--all', action='store_true', help='print every path')
    a = p.parse_args()
    pattern = re.compile(a.grep, re.I) if a.grep else T.PAT
    archives = [a.archive] if a.archive else [
        f['name'] for f in json.load(get('https://archive.org/metadata/' + urllib.parse.quote(a.item))).get('files', []) if ARCHIVE.search(f['name'])]
    if not archives:
        print('no ZIP, RAR or 7z file in', a.item)
    for archive in archives:
        print(archive)
        try:
            images = packed_images(a.item, archive)
        except OSError as e:
            print('  not readable:', e)
            continue
        if not images:
            print('  no disc image listed')
        for name, size, url in images:
            try:
                note, volume, files, missing = read_image(url)
            except OSError as e:
                note, volume, files, missing = 'not readable: %s' % e, '', [], []
            print('  %s (%.0f MB) - %s; volume %r, %d entries%s' % (name, size / 1e6, note, volume, len(files), ', %d folders not reached' % len(missing) if missing else ''))
            for path, date, n in files:
                if a.all or pattern.search(path):
                    print('    %s  %s  %d' % (path, date, n))
            for folder in missing:
                if a.all or pattern.search(folder):
                    print('    folder not reached%s: %s' % (' but matching' if pattern.search(folder) else '', folder))
            time.sleep(1)


if __name__ == '__main__':
    main()
