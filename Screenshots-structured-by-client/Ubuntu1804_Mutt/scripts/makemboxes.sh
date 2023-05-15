#!/bin/bash
#wid=$(xdotool search --desktop 0 "thunderbird")
#xdotool windowactivate $wid
emls=*.eml
for mail in $emls
do
  echo "Converting $mail"
  formail -b < $mail > $mail.mbox
#  $1 $mail &
#  sleep 20
#  gnome-screenshot -w --file ~/shared/$2-${mail##*/}.png
#  sleep 5
#  xdotool keydown Alt F4 keyup F4 Alt
#  sleep 5
done
