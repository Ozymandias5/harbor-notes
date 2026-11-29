# Handover: Harbor Notes (EC2)

From: previous contractor (left last week). To: you.

- Runs on one EC2 instance (Ubuntu 24.04, t3.large). I sized it big "to be safe", never checked usage.
- Deployed with Docker Compose from this repo. App is public on port 80.
- I opened 5000 and 5432 while testing and used my own DB GUI client. Never cleaned up.
- We all SSH in with one shared key pair (`legacy-key`), allowed from anywhere.
- Python/Postgres images: whatever was current when I built it.

## Client rules (from the ops lead)

- Monthly budget for this instance: **USD 25** (compute + storage + public IPv4).
- Ops staff use the AWS Console only. No one should need a laptop key or a VPN.
- The site must stay public on port 80.
- The visits table must be preserved (it is the only data we have).
- Maintenance window: **5 minutes** of downtime maximum.
