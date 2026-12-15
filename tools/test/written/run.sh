#!/bin/zsh
# run.sh <shot|pdf|dom> <name> <hash> [width height]
# Opens $D/test.html#<hash> in headless Edge; the hash is a list of harness.js steps such as light&seed2&export.
# Build test.html first:  python3 tools/test/written/preview.py $D/test.html <slug> tools/test/written/harness.js
# Output goes to $D/shots/<name>.{png,pdf,html}. Edge will not lay a page out narrower than about 492 px.
D=${SCRATCH:-/tmp/written_map_tests}
EDGE="/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"
W=${4:-1440}; H=${5:-900}
mkdir -p $D/shots; rm -rf $D/prof_$2
case $1 in
  shot) OUTARG="--screenshot=$D/shots/$2.png" ;;
  pdf) OUTARG="--print-to-pdf=$D/shots/$2.pdf --no-pdf-header-footer" ;;
  dom) OUTARG="--dump-dom" ;;
esac
if [[ $1 == dom ]]; then
  "$EDGE" --headless=new --disable-gpu --no-first-run --user-data-dir=$D/prof_$2 --window-size=$W,$H --virtual-time-budget=9000 ${=OUTARG} "file://$D/test.html#$3" > $D/shots/$2.html 2>/dev/null &
else
  "$EDGE" --headless=new --disable-gpu --no-first-run --user-data-dir=$D/prof_$2 --window-size=$W,$H --virtual-time-budget=9000 ${=OUTARG} "file://$D/test.html#$3" 2>/dev/null &
fi
PID=$!; for i in $(seq 1 45); do sleep 1; kill -0 $PID 2>/dev/null || break; done; kill $PID 2>/dev/null; echo "$2 done"
