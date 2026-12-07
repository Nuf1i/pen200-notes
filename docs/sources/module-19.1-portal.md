# Module 19. Port Redirection and SSH Tunneling — source capture (OffSec portal)

Module page (holds 19.1): https://portal.offsec.com/courses/pen-200-44065/learning/port-redirection-and-ssh-tunneling-48849/port-redirection-and-ssh-tunneling-48923

Module intro — Learning Units:
- Port Forwarding on *NIX and Windows Machines
- SSH Tunneling on (and between) *NIX and Windows Machines

Later sections (not yet read): 19.2 Port forwarding with Linux tools (19.2.1-19.2.3); 19.3 SSH tunneling (19.3.1-19.3.5); 19.4 Port forwarding with Windows tools (19.4.1 ssh.exe ...).

== 19.1 Why port redirection and tunneling? ==
Learning Objectives: difference between common network layouts; impact of common network security devices; when to use port redirection and tunneling.

Key points (paraphrased for notes):
- Flat network: every device can talk to every other freely; little/no access limiting. Poor security: one compromised host -> attacker reaches all hosts -> easy lateral spread.
- Segmented network: broken into subnets, each a purpose-specific group; cross-subnet/host access granted only when necessary. Limits attacker: one compromise no longer gives free access to everything.
- Admins add traffic controls into/out of/across the network.
- Firewalls: endpoint software (Linux kernel via iptables; Windows Defender Firewall) or physical infrastructure features or standalone hardware firewall filtering all traffic. Drop unwanted inbound packets; stop malicious traffic traversing/leaving; allow only a few hosts to reach a privileged server's port; block hosts/subnets from the wider internet.
- Most firewalls allow/block by rules on IP addresses + port numbers (limited). Deep Packet Inspection (DPI) monitors the CONTENT of incoming/outgoing traffic and terminates based on rules — finer-grained.
- Admin boundaries stop arbitrary data movement; as attacker those are exactly the boundaries we must traverse -> need strategies to work around restrictions.
- Port redirection (umbrella term for port forwarding types): modifies data flow by redirecting packets from one socket to another.
- Tunneling: encapsulating one data stream within another, e.g. HTTP inside SSH, so externally only SSH traffic is visible.
- Module approach: practical examples, start lowest complexity, increase toward hardened environments; each technique applied to a slightly different network config. Only SSH tunneling covered here; more advanced methods in a later module.
- Topologies from chaining can be unintuitive; understand each technique fully before advancing.

19.1: no command listings, no tables, no figure captions in extracted text, no exercise prompts (exercises begin in 19.2+).
