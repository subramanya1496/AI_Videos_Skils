while [ ! -f /home/claude/work/linux12/reels/go ]; do sleep 5; done
cd /home/claude/work/linux12/reels
for k in 1 2 3; do while [ ! -f r$k/audio/meta.json ]; do sleep 8; done; done
for k in 1 2 3; do python3 rr.py $k; done
