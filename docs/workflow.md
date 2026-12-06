## 1. Linux Setup & System Info
- Hostname: `mozhdehdarvishi` (VMware VM)
- OS: Ubuntu 26.04.1 LTS
- Kernel: `7.0.0-44-generic`
- Installed tools with `apt`: `git` (2.53.0), `python3` (3.14.4), `python3-venv`, `traceroute`, `docker.io` (29.1.3)
- Checked the project folder in `/home/mozhdeh/git_linux_data_pipeline` using `pwd`, `ls -la`, `tree`, & `find . -maxdepth 2 -not -path '*/.*'`.

### Permissions & Archive
- Changed permissions with `chmod +x src/process_logs.py`, `chmod 640 data/events.csv`, & `chmod 750 src`. I also made a test file with limited access using `chmod 600 sample_restricted.tmp`.
- File vs folder permissions: for a file, `r`, `w`, & `x` mean read, edit, & run. For a folder, `r` lets you list files inside it, `w` lets you add or delete files, & `x` lets you enter (`cd`) the folder.
- Made a compressed backup of `data/` with `tar -czf input-data.tar.gz data/` & checked its files with `tar -tzf input-data.tar.gz`.

## 2. System Health
- Uptime (`uptime`): `up 3 hours, 17 minutes`, load average around `0.03 - 0.10`
- RAM (`free -h`): `3.3Gi` total, `1.7Gi` used, `1.6Gi` available (`8.4Gi` swap mostly free)
- Disk (`df -h`): `/` (`/dev/sda1`) is `11G` total (`8.2G` used, `2.2G` free, `79%`), `/home` (`/dev/sda4`) is `9.2G` (`1%` used)
- CPU / Processes (`top`): checked running processes; CPU was around `51.9%` idle with normal background VM tasks.

## 3. Network Check
- IP & interface (`ip addr show` / `ip route`): interface `ens33`, local IP `192.168.30.128/24`, default gateway `192.168.30.2`.
- Gateway ping: tested `ping -c 4 192.168.30.2`.
- Traceroute: ran `traceroute example.com`. Hop 1 reached `_gateway (192.168.30.2)` in ~13 ms, & the next hops showed `* * *` because of VMware NAT / firewall blocking ICMP.

## 4. Git & GitHub Steps
- Auth: used an SSH key (`ed25519`) for GitHub so I do not put any password, token, or private key in the repo.
- Branches & PR: wrote the Python script on `feature/log-processor`, pushed it, & merged it into `main` with a Pull Request on GitHub. Also made `docs/project-guide` for docs.
- Stash: used `git stash`, `git stash list`, & `git stash pop` to save a temporary edit in `README.md` & bring it back later.
- Diff & Log:
  - `git diff` showed new lines (`+`) before `git add`, & `git diff --staged` showed changes ready for commit.
  - `git log --oneline --graph --all` showed the branch history & merge commits clearly.
- Merge & Conflict: first saw a `Fast-forward` merge when `main` had no new commits. Then I edited the same line of `README.md` differently on two branches to get a Merge Conflict, fixed the conflict lines by hand, & committed it.
- HEAD, `revert` vs `reset`, & `amend`:
  - `HEAD` points to the current branch & last commit (checked commit details with `git show`).
  - `git reset` moves the branch back & changes history, so it is risky on shared branches. `git revert` is safer because it makes a new commit to undo an old one.
  - Tried `git commit --amend` on a local commit (`a98a44f`) before pushing; changing the message gave it a new commit hash. Then I undid that test commit with `git revert`.
- Remotes: checked `git remote -v` & `git branch -vv`. `git fetch` downloads updates without changing my files, `git pull` downloads & merges them, & `git push` sends my commits to GitHub (`origin`).

## 5. Docker & DevOps
### Docker Commands
- `docker images`: shows the Docker images saved on my system with their tag & size.
- `docker ps -a`: lists all containers (running & stopped) & their status.
- `docker logs <container>`: shows the output messages printed by a container.
- `docker inspect <container>`: shows full details about a container (settings, folders, & network) in JSON.

### Simple DevOps Flow
1. Code & version: do changes on separate Git branches (`feature/...`, `docs/...`) with clear commit messages.
2. Review & merge: open a Pull Request on GitHub & merge into `main`.
3. Build: create a Docker image from `Dockerfile` using `docker build`.
4. Test: run the container with sample CSV data & check that `daily_summary.csv` is created properly.
5. Release: tag the working image (like `log-processor:1.0`) so it can run the same way on any machine.
