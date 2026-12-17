"""Temple darshan planner."""
TEMPLES=[("Tirupati Balaji","3:00 AM - 11:30 PM",180,"Book SSD token / online slot; tonsure optional"),
("Vaishno Devi","24 hours (yatra slip)",120,"13 km trek; register at Katra"),
("Kashi Vishwanath","3:00 AM - 11:00 PM",60,"Sugam darshan ticket saves time"),
("Somnath","6:00 AM - 9:30 PM",30,"Light & sound show evening"),
("Meenakshi Madurai","5:00 AM - 10:00 PM",45,"No phones inside; dress modestly"),
("Jagannath Puri","5:00 AM - 11:00 PM",50,"Mahaprasad at Ananda Bazaar")]
def queue_estimate(base,festival=False,weekend=False):
    q=base
    if weekend: q*=1.6
    if festival: q*=3.0
    return round(q)
def main():
    for name,timing,queue,note in TEMPLES:
        print(f"{name:<20} {timing:<24} queue ~{queue} min | weekend {queue_estimate(queue,weekend=True)} | festival {queue_estimate(queue,festival=True)}")
        print(f"   {note}")
    print("\nGolden rule: reach 30 min before opening for shortest darshan.")
    print("Carry government ID; many temples have free cloak rooms.")
if __name__=="__main__": main()
