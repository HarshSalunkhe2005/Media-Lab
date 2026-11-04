ML=../../plugins/media-lab/skills/media-lab/scripts/medialab
declare -A P=([01-linkedin-carousel]=linkedin [02-short-captions]=shorts [03-yt-thumbnail]=yt-thumb [04-event-poster]=ig-feed [05-quote-card]=ig-feed [06-launch-video]=reels [07-ig-story]=story [08-redesign-bland]=ig-feed)
for arm in plain skill; do for b in "${!P[@]}"; do
  for f in $(ls $arm/$b 2>/dev/null | grep -iE '\.(png|mp4)$' | grep -v frames); do
    r=$(python $ML check -p ${P[$b]} --json $arm/$b/$f 2>&1 | python -c "import sys,json
try:
  d=json.load(sys.stdin); c=d.get('checks',d.get('results',[]))
  fs=[x for x in c if str(x.get('status','')).upper()=='FAIL'];ws=[x for x in c if str(x.get('status','')).upper()=='WARN']
  print(f'FAIL={len(fs)} WARN={len(ws)} ' + '; '.join((x.get('name') or x.get('check',''))+': '+str(x.get('detail',x.get('message','')))[:70] for x in fs+ws))
except Exception as e: print('parse error')")
    echo "$arm | $b | $f | $r"
  done; done; done | sort
