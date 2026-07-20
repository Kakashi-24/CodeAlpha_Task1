from scapy.all import sniff

def packet_callback(packet):

    print("=" * 50)

    if packet.haslayer("IP"):
        print("Source IP:", packet["IP"].src)
        print("Destination IP:", packet["IP"].dst)
        print("Protocol:", packet["IP"].proto)

    if packet.haslayer("Raw"):
        payload = packet["Raw"].load
        print("Payload:")
        print(payload)

print("Capturing packets... Press Ctrl+C to stop.\n")

sniff(prn=packet_callback, store=False)