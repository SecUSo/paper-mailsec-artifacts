#!/bin/bash
echo "This script makes screenshots of emails in mut. 
Usage: makemuttscreenshots.sh <prefix for the screenshots>"
export DESKTOP=:0
sleep 2
#xdotool search --desktop 0 "pinentry" key p r e c k e y Return
#xdotool key p r e c k e y Return
#sleep 2
mkdir /home/vagrant/sharedfolder/screenshots
#wid=$(xdotool search --desktop 0 "thunderbird")
#xdotool windowactivate $wid
#sleep 3
mails=*.mbox
for mail in $mails
do
  echo "Handling $mail"
  xdotool exec mutt -f $mail
  xdotool key Return
  sleep 1
  gnome-screenshot -w --file ~/sharedfolder/screenshots/$1-${mail##*/}.png &> /dev/null
  sleep 1
  xdotool key x
  xdotool key x
done
