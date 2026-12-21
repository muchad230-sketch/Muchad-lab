# TryHackMe + Termux

## ping tryhackme.com
- IP: 64.239.123.1
- 3 packets sent, 3 received, 0% loss

## nslookup tryhackme.com
- DNS server: 8.8.8.8
- IPs: 64.239.123.1 and 64.239.109.1

## curl -I https://tryhackme.com
- HTTP/2 200 means the website works
- Server: Vercel
- Framework: Next.js
- Security header: strict-transport-security

## Linux flag search
- find linux-practice -name "flag.txt"
- grep -R "MUCHAD" linux-practice
- chmod 600 gives -rw-------, owner only

## How the web works
- curl -s https://example.com -o page.html
- grep -i "<title>" page.html
- Browser reads HTML and renders it as a page

## HTTP status codes
- 200 means OK
- 404 means page not found
- 2xx success, 3xx redirect, 4xx client error, 5xx server error

## DNS records
- A record: name to IPv4
- AAAA record: name to IPv6
- MX record: mail server, google.com uses smtp.google.com
- TXT record: verification and email security, example.com has v=spf1 -all

## Ports and services
- 80 HTTP, 443 HTTPS, 53 DNS, 22 SSH
- python -m http.server 8000 --bind 127.0.0.1 &
- curl -I http://127.0.0.1:8000 returned HTTP 200
- 127.0.0.1 is localhost, my own phone

## Encoding and hashing
- echo -n "MUCHAD" | base64 gives TVVDSEFE
- Base64 can be decoded by anyone, it is not encryption
- echo -n "MUCHAD" | sha256sum gives a hash
- Changing MUCHAD to muchad changes the whole hash
