"""Que video se esta haciendo: VID=<carpeta de videos/>; sin VID, el de las verguenzas (rutas de siempre)."""
import os, json
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); VID = os.environ.get('VID', '')
D = os.path.join(R, 'videos', VID) if VID else R; B = os.path.join(R, 'build', VID) if VID else os.path.join(R, 'build'); os.makedirs(B, exist_ok=True)
CFG = json.load(open(os.path.join(D, 'video.json'))) if VID else {}
PLANOS = os.path.join(D, 'planos.json'); FINAL = os.path.join(D, 'final'); GUION = os.path.join(D, 'guion.txt') if VID else os.path.join(R, 'src', 'guion.txt')
