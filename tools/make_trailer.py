#!/usr/bin/env python3
"""Cuts the YouTube trailers from the captured clips (trailer/clips), caption cards (trailer/cards) and music bed.

Outputs:
  trailer/VOLTEDGE_trailer_1080p.mp4   16:9 1920x1080 60fps, ~47s
  trailer/VOLTEDGE_short_1080x1920.mp4 9:16 vertical for YouTube Shorts, ~21s
Needs ffmpeg. Run from anywhere: python3 tools/make_trailer.py
"""
import os, subprocess, tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'trailer')
CL, CD = os.path.join(ROOT, 'clips'), os.path.join(ROOT, 'cards')
FPS = 60
TMP = tempfile.mkdtemp(prefix='ve_trailer_')


def run(args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + args, check=True)


ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', str(FPS),
       '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2']


def clip_seg(out, src, ss, dur, card=None, fin=True, fout=True, vertical=False, sfx=0.55, plain_bg=False):
    """A slice of a gameplay clip, optional caption card on top, game audio high-passed so it sits under the music."""
    ins = ['-ss', str(ss), '-t', str(dur), '-i', os.path.join(CL, src + '.mp4')]
    if vertical and plain_bg:
        v = (f'color=c=0x06040c:s=1080x1920:r={FPS}:d={dur}[bg];'
             '[0:v]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2-40:shortest=1[v0]')
    elif vertical:
        v = ('[0:v]split[a][b];'
             '[a]scale=-2:1920,crop=1080:1920,boxblur=24:2,eq=brightness=-0.18:saturation=1.2[bg];'
             '[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2-40[v0]')
    else:
        v = '[0:v]null[v0]'
    if card:
        ins += ['-loop', '1', '-t', str(dur), '-i', os.path.join(CD, 'card_' + card + '.png')]
        fades = []
        if fin: fades.append('fade=in:st=0:d=0.18:alpha=1')
        if fout: fades.append(f'fade=out:st={dur - 0.18:.2f}:d=0.18:alpha=1')
        v += f';[1:v]format=rgba{"," if fades else ""}{",".join(fades)}[cap];[v0][cap]overlay=0:0[v]'
    else:
        v += ';[v0]null[v]'
    a = f'[0:a]highpass=f=900,volume={sfx},afade=in:d=0.05,afade=out:st={dur - 0.06:.2f}:d=0.06[a]'
    run(ins + ['-filter_complex', v + ';' + a, '-map', '[v]', '-map', '[a]', '-t', str(dur)] + ENC + [out])


def card_seg(out, card, dur, W=1920, H=1080):
    """A full-screen title card with a little analog noise, faded in and out."""
    v = (f'[0:v]format=yuv420p,noise=alls=7:allf=t,fade=in:st=0:d=0.25,fade=out:st={dur - 0.25:.2f}:d=0.25[v]')
    run(['-loop', '1', '-t', str(dur), '-framerate', str(FPS), '-i', os.path.join(CD, 'card_' + card + '.png'),
         '-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=48000:cl=stereo',
         '-filter_complex', v, '-map', '[v]', '-map', '1:a', '-t', str(dur)] + ENC + [out])


def assemble(segs, out, music_gain=0.95):
    lst = os.path.join(TMP, os.path.basename(out) + '.txt')
    with open(lst, 'w') as f:
        for s in segs: f.write(f"file '{s}'\n")
    cat = os.path.join(TMP, 'cat_' + os.path.basename(out))
    run(['-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', cat])
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', cat]))
    a = (f'[1:a]atrim=0:{dur:.2f},asetpts=N/SR/TB,volume={music_gain},afade=in:d=0.4,afade=out:st={dur - 2.5:.2f}:d=2.5[m];'
         f'[0:a][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]')
    run(['-i', cat, '-i', os.path.join(CL, 'music.mp4'), '-filter_complex', a, '-map', '0:v', '-map', '[a]',
         '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out])
    print(out, f'{dur:.1f}s')


def main_trailer():
    T = lambda n: os.path.join(TMP, f'm{n:02d}.mp4')
    plan = [
        ('card', 'onecut', 1.5),
        ('clip', 'room6', 0.0, 2.0, None),
        ('card', 'nomercy', 1.2),
        ('clip', 'room7', 9.0, 2.0, None),
        ('card', 'noend', 1.2),
        ('clip', 'level3', 0.5, 2.8, 'cap_hook'),
        ('clip', 'room9', 2.0, 2.0, 'cap_deflect'),
        ('clip', 'room8', 0.4, 3.2, 'cap_volt'),
        ('clip', 'room7', 11.5, 2.5, 'cap_rewind'),
        ('clip', 'room10', 4.9, 2.9, 'cap_blackout'),
        ('sect', [('room6', 1.0, 0.8), ('room8', 0.0, 0.8), ('room9', 0.0, 0.8), ('room10', 0.0, 0.5)], None, 'cap_sectors'),
        ('clip', 'room6', 6.0, 3.0, 'cap_score'),
        ('clip', 'menus', 6.5, 3.0, 'cap_levels'),
        ('clip', 'menus', 12.5, 3.5, 'cap_skins'),
        ('clip', 'room9', 4.0, 2.0, None),
        ('clip', 'room6', 2.0, 1.2, None),
        ('clip', 'cover1', 0.5, 4.5, None),
        ('card', 'end', 5.0),
    ]
    segs, n = [], 0
    for p in plan:
        if p[0] == 'card':
            card_seg(T(n), p[1], p[2]); segs.append(T(n)); n += 1
        elif p[0] == 'clip':
            clip_seg(T(n), p[1], p[2], p[3], p[4], sfx=0.35 if p[1] in ('menus', 'cover1') else 0.55); segs.append(T(n)); n += 1
        else:
            parts = p[1]
            for i, (src, ss, d) in enumerate(parts):
                clip_seg(T(n), src, ss, d, p[3], fin=i == 0, fout=i == len(parts) - 1); segs.append(T(n)); n += 1
    assemble(segs, os.path.join(ROOT, 'VOLTEDGE_trailer_1080p.mp4'))


def short():
    T = lambda n: os.path.join(TMP, f's{n:02d}.mp4')
    plan = [
        ('level3', 0.5, 2.8, 's_hook'),
        ('room8', 0.4, 3.2, 's_volt'),
        ('room7', 11.5, 2.5, 's_rewind'),
        ('room9', 4.0, 2.0, 's_endless'),
        ('room10', 4.9, 2.9, 's_endless'),
        ('cover1', 0.5, 4.5, 's_logo'),
    ]
    segs = []
    for i, (src, ss, dur, card) in enumerate(plan):
        keep = i > 0 and plan[i - 1][3] == card
        nxt = i + 1 < len(plan) and plan[i + 1][3] == card
        clip_seg(T(i), src, ss, dur, card, fin=not keep, fout=not nxt, vertical=True, plain_bg=src == 'cover1'); segs.append(T(i))
    assemble(segs, os.path.join(ROOT, 'VOLTEDGE_short_1080x1920.mp4'))


if __name__ == '__main__':
    main_trailer()
    short()
