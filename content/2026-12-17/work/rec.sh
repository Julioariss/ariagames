#!/bin/zsh
W=5FFF9AB9-B501-4B7A-8D5F-686A778CBAF6; WB=com.julioaris.zipzapkarts.watchkitapp
A=~/Developer/KartWatchGP2D/dist/dd_rec/Build/Products/Debug-watchsimulator/ZipZapKarts.app
cd ~/Documents/Claude/Projects/ariagames/content/2026-12-17/work
pkill -f "simctl io" 2>/dev/null
xcrun simctl boot $W 2>/dev/null; sleep 20
xcrun simctl install $W $A
for t in 3 0 6; do
 xcrun simctl terminate $W $WB 2>/dev/null
 env SIMCTL_CHILD_KW_DBG_AUTO=1 SIMCTL_CHILD_KW_DBG_FIXDT=60 xcrun simctl launch $W $WB -autorace $t -critter 2 -vehicle 0 -autopilot -AppleLanguages "(en)" >/dev/null
 sleep 12
 xcrun simctl io $W recordVideo --codec=h264 --force k_t$t.mov >/dev/null 2>&1 & B=$!
 sleep 16; kill -INT $B; wait $B 2>/dev/null; echo REC $t
done
xcrun simctl shutdown $W
echo RECDONE
