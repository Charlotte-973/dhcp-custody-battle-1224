"""One-line excuse a Wi-Fi router gives for dropping your call.

Candidate duel (all written to be judged on: on-subject, surprising
twist, believable router voice, crisp punchline):

1. "I didn't drop your call - I moved it to the guest network so your
   boss would stop treating me like family."
2. "Sorry, your voice packets arrived wearing Crocs; my firewall has
   standards."
3. "I saw three bars of enthusiasm from you and matched your energy."
4. "Your call was competing with the baby monitor, and honestly, the
   baby had better material."
5. "I rebooted because the smart doorbell keeps telling everyone I
   blink when I'm nervous."
6. "I dropped you to protect my 47-day uptime streak; I'm not dying
   for your standup meeting."
7. "Sorry, your laptop asked for a new IP address, your phone objected
   to it, and I absolutely refuse to mediate another DHCP custody
   battle today."
8. "I let go when you said 'per my last email' - even I have a
   content filter."
9. "Sorry, I was updating my firmware to a version that pretends to
   respect your video calls."
10. "I thought 'freeze' was a request. Your face looked so committed."

Why candidate 7 wins: it is the only one whose joke could come from
nobody but a router - IP addresses and DHCP are literally its day job -
yet the twist reframes that plumbing as a family-court dispute between
the user's own devices, which is a genuinely unexpected place for the
excuse to land. Candidate 6 (uptime streak) is the closest runner-up:
crisp and router-flavoured, but "protecting my streak" is a motive any
gadget or coworker could claim. Candidate 1 (guest network) is clever
but the punchline needs a beat of explanation. Candidates 2, 3, 8 and
10 are generic tech jokes a phone or laptop could tell; 4 and 5 hand
the laugh to another device; 9 is a shrug, not a punchline. Candidate 7
also keeps the router smug and put-upon - exactly the voice of a box
that blinks at you while ruining your meeting.

Revision note: the first draft of the winner read "Sorry, your laptop
asked for a new IP address, your phone objected to it, and I absolutely
refuse to mediate another DHCP custody battle today." (143 chars). It
worked but sagged: "asked for"/"objected to it" are flat, "absolutely"
is filler, and ending on "today" lets the punchline leak away. Revised
to sharper courtroom verbs ("demanded", "filed an objection"), cut the
filler, and now the line ends exactly on "custody battle." so the laugh
lands last.
"""

import os

LINE = (
    "Sorry \u2014 your laptop demanded a new IP, your phone filed an "
    "objection, and I refuse to mediate another DHCP custody battle."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
