#!/bin/bash
# Kaynak arşivini kaynak bazlı paketlere böler. Kullanım: ./arsiv_paketle.sh [hedef_dizin]
# Kural: dosya adı ön eki = kaynak; paket sınırı 13 MB (Drive yükleme tavanı).
set -e
OUT="${1:-/tmp/pk}"
cd "$(dirname "$0")"
rm -rf "$OUT"; mkdir -p "$OUT"

build() {
  local name="$1" dir="$2" pattern="$3" limit_mb="${4:-13}"
  local list="$OUT/.l_$name" out="$OUT/$name.zip"
  ( cd "$dir" && find . -maxdepth 1 -type f -name "$pattern" -printf '%f\n' | sort > "$list" )
  local n=$(wc -l < "$list"); [ "$n" -eq 0 ] && { rm -f "$list"; return; }
  { echo "PAKET: $name"; echo "KAYNAK KLASÖRÜ: $dir/"; echo "DOSYA SAYISI: $n"; echo "DESEN: $pattern"; echo "";
    echo "DOSYALAR"; echo "--------"; cat "$list"; } > "$OUT/${name}_ICINDEKILER.txt"
  ( cd "$dir" && zip -q -9 "$out" -@ < "$list" )
  echo "$name: $n dosya, $(du -m "$out" | cut -f1) MB"; rm -f "$list"
}

i=1; pad() { printf "%02d" "$1"; }
for p in tabariV tabariVI tabari_ hadaiq ibnath leiden mahmudi tarkhal alkamesiah semavi ibnhazm baladhuri belazuri yaqubi iklil10 muthir trm0 mihan lahuf ikd manakib amali hyderabad test header40 crop40 khalifa AAlexandrina dinawari ibn_saad ibnasakir; do
  build "$(pad $i)_$p" kaynakca "$p*"; i=$((i+1))
done

# degoje_txt: boyut sınırına göre böl
python3 - "$OUT" <<'PY'
import os,sys,subprocess
out=sys.argv[1]; src=os.path.join(os.path.dirname(os.path.abspath(__file__)),'degoje_txt')
fs=sorted([f for f in os.listdir(src) if os.path.isfile(os.path.join(src,f))], key=lambda f:-os.path.getsize(os.path.join(src,f)))
LIM=13*1048576; parts,cur,cursz=[],[],0
for f in fs:
    s=os.path.getsize(os.path.join(src,f))
    if cur and cursz+s>LIM: parts.append(cur); cur,cursz=[],0
    cur.append(f); cursz+=s
if cur: parts.append(cur)
for i,p in enumerate(parts,1):
    lst=f'{out}/.dg{i}'; open(lst,'w').write('\n'.join(p)+'\n')
    n=f'32_Degoje_{i:02d}'
    subprocess.run(['zip','-q','-9',f'{out}/{n}.zip','-@'],cwd=src,stdin=open(lst),check=True)
    open(f'{out}/{n}_ICINDEKILER.txt','w',encoding='utf-8').write(f"PAKET: {n}\nKAYNAK KLASÖRÜ: degoje_txt/\nDOSYA SAYISI: {len(p)}\n\nDOSYALAR\n--------\n"+'\n'.join(p)+'\n')
    print(f"{n}: {len(p)} dosya, {os.path.getsize(f'{out}/{n}.zip')/1048576:.1f} MB"); os.remove(lst)
PY
build "33_IIIF" scratch_iiif "*" 
build "34_QA" qa_v423_v34 "*"
echo "---"; find "$OUT" -name '*.zip' | wc -l; du -sh "$OUT"
