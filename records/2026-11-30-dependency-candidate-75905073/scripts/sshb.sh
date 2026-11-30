#!/bin/sh
# usage: sshb.sh HOST CMD...   (HOST in aurora f44 d69 k72 m74); ssh -n always
h=$1; shift
case $h in aurora) ip=71; d=aurora-amd;; m74) ip=74; d=m74;; k72) ip=72; d=k72;; d69) ip=69; d=d69;; f44) ip=70; d=f44;; *) echo bad host; exit 2;; esac
exec ssh -n -i /home/patrick/.ssh/awskey_110724 -o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -o UserKnownHostsFile=/home/patrick/work/put.gd/work/remote-builders/$d/known_hosts patrick@192.168.68.$ip "$@"
