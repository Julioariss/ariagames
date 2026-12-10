#!/bin/zsh
W=5FFF9AB9-B501-4B7A-8D5F-686A778CBAF6; WB=com.julioaris.zipzapkarts.watchkitapp
APP=$(ls -d ~/Developer/KartWatchGP2D/dist/dd_rec/Build/Products/Debug-watchsimulator/*.app | head -1)
cd ~/Documents/Claude/Projects/ariagames/content/2026-12-01/work
xcrun simctl boot $W 2>/dev/null; sleep 5
xcrun simctl install $W "$APP"
run() { # name track critter vehicle
  xcrun simctl terminate $W $WB 2>/dev/null
  env SIMCTL_CHILD_KW_DBG_AUTO=1 SIMCTL_CHILD_KW_DBG_FIXDT=30 SIMCTL_CHILD_KW_DBG_TRACK=$2 SIMCTL_CHILD_KW_DBG_CRITTER=$3 SIMCTL_CHILD_KW_DBG_VEHICLE=$4 xcrun simctl launch $W $WB -AppleLanguages "(en)" -AppleLocale en_US -fullgame >/dev/null
  sleep 9
  xcrun simctl io $W recordVideo --codec=h264 --force kw_$1.mov >/dev/null 2>&1 & B=$!
  sleep 12; kill -INT $B; wait $B 2>/dev/null; echo rec $1
}
run a 0 7 0
run b 2 0 1
run c 4 3 2
echo RECDONE
