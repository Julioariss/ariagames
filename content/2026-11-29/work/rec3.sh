#!/bin/zsh
PB=com.julioaris.novastrike.watchkitapp
W=5FFF9AB9-B501-4B7A-8D5F-686A778CBAF6; WB=$PB.watchkitapp
D=/Users/julioarisserey/Developer/NovaStrike; cd ~/Documents/Claude/Projects/ariagames/content/2026-11-29/work
pkill -f "simctl io" 2>/dev/null
xcrun simctl boot $W 2>/dev/null; sleep 6
xcrun simctl install $W $D/dist/dd5/Build/Products/Debug-watchsimulator/NovaStrike.app
run() { # name key val wait rec
  xcrun simctl terminate $W $WB 2>/dev/null
  env SIMCTL_CHILD_$2=$3 SIMCTL_CHILD_SF_DBG_AUTO=1 SIMCTL_CHILD_SF_DBG_FIXDT=1 SIMCTL_CHILD_SF_DBG_FIRE=1 xcrun simctl launch $W $WB -fullgame >/dev/null
  sleep $4
  xcrun simctl io $W recordVideo --codec=h264 --force c_$1.mov >/dev/null 2>&1 & B=$!
  sleep $5; kill -INT $B; wait $B 2>/dev/null; echo "rec $1"
}
run st5 SF_DBG_STAGE 5 12 45
run st9 SF_DBG_STAGE 9 12 45
run bo2 SF_DBG_BOSS 2 8 50
echo RECDONE
