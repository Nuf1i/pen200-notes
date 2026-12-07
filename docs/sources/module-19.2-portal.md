# Module 19.2 Port forwarding with Linux tools — source capture (OffSec portal)

URLs:
- 19.2.1 A simple port forwarding scenario: https://portal.offsec.com/courses/pen-200-44065/learning/port-redirection-and-ssh-tunneling-48849/port-forwarding-with-linux-tools-48918/a-simple-port-forwarding-scenario-48852
- 19.2.2 Setting up the lab environment: https://portal.offsec.com/courses/pen-200-44065/learning/port-redirection-and-ssh-tunneling-48849/port-forwarding-with-linux-tools-48918/setting-up-the-lab-environment-48851
- 19.2.3 Port forwarding with Socat: https://portal.offsec.com/courses/pen-200-44065/learning/port-redirection-and-ssh-tunneling-48849/port-forwarding-with-linux-tools-48918/port-forwarding-with-socat-48850

== 19.2 intro ==
Objectives: understand port forwarding; when to use it; use Socat for a Linux port forward.
Port forwarding = configure a host to listen on one port and relay all packets received on that port to another destination. Common in admin networking (firewall→web server; home router WAN→LAN device). Attack use: next subsection.

== 19.2.1 Simple scenario ==
Linux Confluence web server vulnerable to CVE-2022-26134 (pre-auth RCE) → reverse shell.
Host has two NICs: one on same network as Kali (direct route), one on internal subnet.
Confluence config has creds + IP:port for PostgreSQL on internal subnet. Want to use those from Kali.
Layout: WAN (Kali) | CONFLUENCE01 straddles WAN+DMZ | PGDATABASE01 in DMZ only (5432).
DMZ = buffer between less-trusted WAN and internal hosts.
Kali in WAN can only route directly to other WAN hosts — cannot reach PGDATABASE01 directly.
CONFLUENCE01 listens 8090; PG listens 5432.
Then set up lab (19.2.2).

== 19.2.2 Lab setup ==
Exploit via Rapid7 PoC curl+OGNL injection (nashorn ProcessBuilder → bash reverse shell). Must URL-decode and understand; modify Confluence IP and reverse shell IP:port; don't fully re-encode `.` `-` `/` or payload may break.
Listener: nc -nvlp 4444. Payload to 192.168.50.63:8090, shell to 192.168.118.4:4444 → shell as confluence user (limited).
ip addr: ens192 192.168.50.63/24 (WAN), ens224 10.4.50.63/24 (DMZ).
ip route: can reach 192.168.50.0/24 via ens192, 10.4.50.0/24 via ens224.
confluence.cfg.xml: hibernate.connection.password=D@t4basePassw0rd!, url jdbc:postgresql://10.4.50.215:5432/confluence, username=postgres.
No psql on CONFLUENCE01; can't install as low-priv confluence. Kali has psql but can't route to 10.4.50.215.
No firewall between Kali and CONFLUENCE01 WAN → can bind ports on WAN iface and connect from Kali → port forward use case.

== 19.2.3 Socat ==
Goal: CONFLUENCE01 listen WAN:2345, forward to 10.4.50.215:5432. Connecting Kali→CONFLUENCE01:2345 ≡ connecting to PG:5432.
Socat often not default-installed; may use static binary.
Command (port >1024 so no root):
  socat -ddd TCP-LISTEN:2345,fork TCP:10.4.50.215:5432
fork = new subprocess per connection (don't die after one).
Then: psql -h 192.168.50.63 -p 2345 -U postgres → password → \l → \c confluence → select * from cwd_user; → Atlassian PKCS5S2 hashes.
hashcat -m 12001 hashes.txt /usr/share/wordlists/fasttrack.txt → cracked database_admin:sqlpass123, hr_admin:Welcome1234, rdp_admin:P@ssw0rd! (among others).
Reuse: kill old socat; new forward SSH:
  socat TCP-LISTEN:2222,fork TCP:10.4.50.215:22
  ssh database_admin@192.168.50.63 -p2222 → shell on PGDATABASE01 (also has ens224 172.16.50.215 — another network).
Alternatives: rinetd (daemon, longer-term); Netcat+FIFO named pipe; iptables if root (+ enable /proc/sys/net/ipv4/conf/[iface]/forwarding=1).
Warning: simple forwards easy to detect (unusual listen ports, outbound from service user).

Exercises (19.2.3 only):
1. Follow steps: port forward + psql to confluence DB; crack database_admin password — what plaintext?
2. Capstone: use that password; new PF for SSH; flag in /tmp/socat_flag on PGDATABASE01.

Figures: 1 network layout; 2 expected PF; 3 Socat in place; 4 Socat to SSH.
