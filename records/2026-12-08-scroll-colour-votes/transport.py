import subprocess,sys
SSH=['ssh','-i','/home/patrick/.ssh/awskey_110724','-o','IdentitiesOnly=yes','-o','StrictHostKeyChecking=yes','-o','UserKnownHostsFile=/home/patrick/work/put.gd/work/remote-builders/aurora-amd/known_hosts','-o','BatchMode=yes','-o','ConnectTimeout=10','patrick@192.168.68.71']
if __name__=='__main__': subprocess.run(SSH+[sys.argv[1]],check=True)
