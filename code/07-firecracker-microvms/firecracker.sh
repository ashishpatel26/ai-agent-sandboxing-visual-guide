API=/tmp/firecracker.socket
# 1. Size the microVM
curl --unix-socket $API -X PUT http://localhost/machine-config \
  -H "Content-Type: application/json" \
  -d '{"vcpu_count": 1, "mem_size_mib": 512}'
# 2. Kernel and root filesystem
curl --unix-socket $API -X PUT http://localhost/boot-source \
  -d '{"kernel_image_path": "vmlinux", "boot_args": "console=ttyS0"}'
curl --unix-socket $API -X PUT http://localhost/drives/rootfs \
  -d '{"drive_id": "rootfs", "path_on_host": "rootfs.ext4",
       "is_root_device": true, "is_read_only": false}'
# 3. Boot
curl --unix-socket $API -X PUT http://localhost/actions \
  -d '{"action_type": "InstanceStart"}'
