from bcc import BPF
import time

with open("bpf_program.c", "r") as f:
    bpf_text = f.read()

b = BPF(text=bpf_text)

print("[*] eBPF Security Tracer running. Ctrl+C to stop.")
print("[*] Filtering desktop noise. Only security-relevant events shown.")
print(f"\n{'TIME':<12} {'PID':<8} {'UID':<6} {'BINARY'}")
print("-" * 70)

def print_event(cpu, data, size):
    event = b["events"].event(data)
    comm = event.comm.decode('utf-8')
    
    if comm.startswith(('xfce', 'wrapper', 'sd-worker', 'lightdm', 'dbus')):
        return
        
    curr_time = time.strftime("%H:%M:%S")
    print(f"{curr_time:<12} {event.pid:<8} {event.uid:<6} {event.fname.decode('utf-8')}")

b["events"].open_perf_buffer(print_event)
while True:
    try:
        b.perf_buffer_poll()
    except KeyboardInterrupt:
        exit()
