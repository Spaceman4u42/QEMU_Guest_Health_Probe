import glob,os,json
v=glob.glob("/dev/virtio-ports/*")
print(json.dumps(dict(virtio_ports=v,kvm_clock=os.path.exists("/sys/devices/system/clocksource/clocksource0/current_clocksource"),load=os.getloadavg()),indent=2))
