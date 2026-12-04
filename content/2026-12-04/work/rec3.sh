#!/bin/zsh
PB=com.julioaris.novastrike.watchkitapp
W=5FFF9AB9-B501-4B7A-8D5F-686A778CBAF6; WB=$PB.watchkitapp
D=/Users/julioarisserey/Developer/NovaStrike; cd ~/Documents/Claude/Projects/ariagames/content/2026-12-04/work
pkill -f "simctl io" 2>/dev/null
xcrun simctl boot $W 2>/dev/null; sleep 6
xcrun simctl install $W $D/dist/dd5/Build/Products/Debug-watchsimulator/NovaStrike.app
run() { # name key val wait rec
  xcrun simctl terminate $W $WB 2>/dev/null
  env SIMCTL_CHILD_$2=$3 SIMCTL_CHILD_SF_DBG_AUTO=1 SIMCTL_CHILD_SF_DBG_FIRE=1 xcrun simctl launch $W $WB -fullgame >/dev/null
  sleep $4
  xcrun simctl io $W recordVideo --codec=h264 --force b_$1.mov >/dev/null 2>&1 & B=$!
  sleep $5; kill -INT $B; wait $B 2>/dev/null; echo "rec $1"
}
run b4 SF_DBG_BOSS 4 9 14
echo RECDONE
