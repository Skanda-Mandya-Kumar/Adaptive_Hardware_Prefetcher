import csv,sys
with open(sys.argv[1]) as f:rows=list(csv.DictReader(f))
maxv=max(int(r["stall_cycles"]) for r in rows) or 1
print(f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{40+25*len(rows)}"><rect width="100%" height="100%" fill="white"/>')
print('<text x="10" y="20" font-size="15">Modeled demand stall cycles</text>')
for i,r in enumerate(rows):
    y=35+25*i;v=int(r["stall_cycles"]);print(f'<text x="10" y="{y+13}" font-size="11">{r["workload"]} / {r["mode"]}</text><rect x="180" y="{y}" width="{500*v/maxv}" height="16" fill="#2563eb"/><text x="{185+500*v/maxv}" y="{y+13}" font-size="10">{v}</text>')
print('</svg>')
