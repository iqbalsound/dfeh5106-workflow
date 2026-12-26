# DFEH-5106 Ethical Hacking: Git Workflow and Release Task

BS Digital Forensics and Cyber Security, Semester 5, Department of IT, FEST, Hamdard University
Course teacher: Iqbal Uddin Khan, Assistant Professor

## 1. Why this task

In December 2026, Redis reported an incident in its development systems. Unauthorized GitHub Actions workflows were added using stolen tokens, about 8.4 MB of backup data from 26 entry-level databases was retrieved, and package signing keys were replaced. No software was found to be modified, replaced or published. Source: https://redis.io/blog/security-incident-redis-development-systems-122026/

You will build the same kind of pipeline that was abused, in a small and safe form: branch, commit, review, tag, automated workflow and release. You will also build one small defensive tool of your own.

## 2. Workflow

![Workflow](docs/workflow.png)

| Term | Meaning | Incident link |
|---|---|---|
| main | Protected, trusted branch | What users rely on |
| Branch | Your private line of work | Limits the effect of a mistake |
| Commit and push | Save a change and upload it | Leaves an audit trail |
| Pull request | Ask for review before merging | Stops unreviewed change |
| Tag | Fixed name for one version | Identifies what was released |
| Workflow | Steps GitHub runs automatically | The part the attacker added |
| Token | Temporary key used by the workflow | What must be protected |
| Release | Published files with checksum | What users download |

## 3. Rules

- Use only made-up data. Never commit a real password, key, token or personal data. For fake secrets use the prefix FAKE_.
- Test only files and systems you own or are authorised to use. No tool in this task scans or attacks another system.
- Use your roll ID only. This repository is public, so do not add your name, phone or email address.
- Work only inside students/YOUR-ID/. Do not change the main branch or the workflow file.
- Use Python 3 standard library only.

## 4. Student task, step by step

ID in the commands means your roll ID, using letters, digits and hyphens only. Tool number = your class serial number (if the class has more than 40 students, start again at 01).

### Step 1: One-time setup

Create a GitHub account. Then:

```bash
sudo apt install git python3
git config --global user.name "ID"
git config --global user.email "YOUR-USERNAME@users.noreply.github.com"
ssh-keygen -t ed25519 -C "ID"
cat ~/.ssh/id_ed25519.pub
```

Add the printed public key in GitHub, Settings, SSH and GPG keys. Never share the private key. Test with:

```bash
ssh -T git@github.com
```

### Step 2: Fork, clone and create your branch

Open https://github.com/iqbalsound/dfeh5106-workflow and choose Fork. This makes your own copy, and you work only there. In your fork, open the Actions tab and enable workflows. Do this before you push any tag.

```bash
git clone git@github.com:YOUR-USERNAME/dfeh5106-workflow.git
cd dfeh5106-workflow
git switch -c student/ID
cp -r template students/ID
cd students/ID
```

### Step 3: Build and test your tool

Look at examples/url-defang first. Edit tool.py (write your logic in analyse), test_tool.py, sample.txt and README.md.

```bash
python3 tool.py sample.txt
python3 -m unittest -v
python3 tool.py --version
```

### Step 4: Commit and push (at least three meaningful commits)

```bash
git add .
git commit -m "Add first version of my tool"
git push -u origin student/ID
git log --oneline
```

### Step 5: Pull request

In your fork choose Compare and pull request. Base repository iqbalsound/dfeh5106-workflow, base main; head repository your fork, compare student/ID. Describe what your tool does. Review one classmate's pull request by leaving one useful comment. Do not merge.

### Step 6: Create your release

```bash
git switch student/ID
git status
git tag -a r-ID-v1.0.0 -m "First release by ID"
git push origin r-ID-v1.0.0
```

Open the Actions tab of your fork and wait for a green tick. Your release then appears under Releases in your fork with a zip file and SHA256SUMS.txt.

### Step 7: Verify your release

Download both files into one folder and run:

```bash
sha256sum -c SHA256SUMS.txt
```

### Step 8: Second version

Improve the tool, set VERSION = "1.1.0", add one test, commit, push, then tag r-ID-v1.1.0. Do not move or reuse an old tag.

## 5. Choose your tool

| No. | Tool | Input | Reports | Incident link |
|---|---|---|---|---|
| 01 | Secret scanner | Source file | Strings that look like keys or tokens | Compromised access key |
| 02 | Token entropy meter | List of strings | Highly random strings | Stolen tokens |
| 03 | .env leak checker | .gitignore file | Secret file types not ignored | Stored credentials |
| 04 | Unpinned Action finder | Workflow YAML | uses: lines not pinned to a commit SHA | Malicious workflows |
| 05 | Workflow permission auditor | Workflow YAML | write-all or unnecessary write scopes | Token abuse |
| 06 | Risky trigger detector | Workflow YAML | pull_request_target and similar triggers | CI/CD abuse |
| 07 | Pipe-to-shell detector | Script or YAML | curl or wget piped to a shell | Workflow injection |
| 08 | Redis config auditor | redis.conf | protected-mode off, open bind, no password | Redis hardening |
| 09 | Redis ACL linter | users.acl | nopass users and all-command access | Least privilege |
| 10 | Listening port auditor | Saved ss -ltn output | Services open on all addresses | Exposed services |
| 11 | Failed login analyser | Sample auth log | Repeated failures per source IP | Password guessing |
| 12 | Redis log analyser | Sample Redis log | Authentication errors and config changes | Detection |
| 13 | Password strength checker | Made-up passwords | Weak passwords and reasons | Sign-in guessing |
| 14 | Passphrase generator | Word list | Random passphrases using secrets module | Credential rotation |
| 15 | Key rotation reminder | CSV of key name and date | Keys older than 90 days | Key replacement |
| 16 | GPG fingerprint checker | Fingerprint text | Mismatch with the expected fingerprint | New signing keys |
| 17 | APT source auditor | APT source file | Repositories without Signed-By | Package trust |
| 18 | RPM repo auditor | .repo file | gpgcheck=0 or missing gpgkey | Package trust |
| 19 | File hash manifest | List of file contents | SHA-256 of each line or block | Release integrity |
| 20 | Hash verifier | SHA256SUMS style text | Entries that do not match | Release review |
| 21 | Dependency pin checker | requirements.txt | Packages without an exact version | Supply chain |
| 22 | Dockerfile linter | Dockerfile | latest tag and root user | Supply chain |
| 23 | IOC matcher | Sample log | Matches against your own indicator list | Indicators |
| 24 | IP address classifier | List of IP addresses | Public, private and loopback | Log triage |
| 25 | Timeline builder | Dated event lines | Events sorted by time, gaps over one day | Incident timeline |
| 26 | Git log auditor | Saved git log output | Commits from unknown authors | Engineer accounts |
| 27 | Commit hour checker | Saved git log output | Commits outside working hours | Anomaly detection |
| 28 | Security header checker | Saved HTTP headers | Missing security headers | Web hardening |
| 29 | HSTS analyser | Saved HTTP headers | Missing or short max-age | HSTS section |
| 30 | TLS policy checker | Web server config | TLS 1.0 and 1.1 enabled | TLS section |
| 31 | Capture CSV summariser | Wireshark CSV from your own lab | Count of cleartext and TLS packets | Sniffing section |
| 32 | Suspicious URL scorer | List of URLs | IP hosts, @ signs, punycode | Social engineering awareness |
| 33 | Email header analyser | Sample email headers | SPF, DKIM or DMARC failures | Social engineering awareness |
| 34 | EICAR hash detector | List of SHA-256 values | The published EICAR test file hash | SET and EICAR section |
| 35 | Breach prefix demo | Made-up password list | Local k-anonymity style SHA-1 prefix match, no network | k-anonymity |
| 36 | PII masker | Made-up CSV | Emails and phone numbers to mask | Backup data exposure |
| 37 | Backup encryption checker | File header hex list | Backups that are plain zip or SQL, not encrypted | Backup protection |
| 38 | File permission auditor | Saved ls -l output | World-writable or loose key files | Least privilege |
| 39 | Cron job auditor | Saved crontab | Jobs that download or run from /tmp | Persistence detection |
| 40 | JWT claim viewer | Made-up JWT | Expired or missing exp claim (no signature check) | Token handling |

## 6. Submit

Send through the class channel: your pull request link, your v1.1.0 release link, and answers to these questions in your tool README.

1. Which step in this workflow runs code automatically, and with what permission?
2. If someone stole a token with write access, what could they change here?
3. Which two controls in this repository reduce that risk?
4. Why is a checksum in the same release not enough to prove who made it?

## 7. Marking (20 marks)

| Item | Marks |
|---|---|
| Correct branch and at least three clear commits | 4 |
| Tool works on the sample and has sensible tests | 6 |
| Pull request and one peer review comment | 3 |
| Both releases published and checksum verified | 4 |
| README and four answers | 3 |

## 8. Common errors

| Error | Fix |
|---|---|
| Permission denied (publickey) | Add the public key to GitHub and run ssh -T again |
| Push rejected with 403 or not found | Clone your own fork, not the teacher repository |
| No workflow run after pushing the tag | Enable workflows in the Actions tab of your fork, then push the next version tag |
| Bad tag | Use exactly r-ID-v1.0.0 |
| Template not changed or test failed | Fix your code, commit, then tag the next version, for example 1.0.1 |
| VERSION does not match | Make VERSION in tool.py equal to the tag number |

## 9. Sample prompt to build your project

You may use an AI assistant to help you build. Copy this prompt, replace the four items in capital letters (ID, TOOL NUMBER, TOOL NAME and the table details), and paste it.

```text
I am a student in an Ethical Hacking course. Help me build a small DEFENSIVE
tool in Python 3 and release it using a Git workflow.

My roll ID: ID
My tool: TOOL NUMBER, TOOL NAME
Input: INPUT FROM THE TABLE
It must report: REPORTS FROM THE TABLE

Rules for the code:
- Python 3 standard library only, no network access, no attacks or scanning.
- Files go in students/ID/: tool.py, test_tool.py, sample.txt, README.md.
- tool.py keeps VERSION = "1.0.0", analyse(text) returning a list of strings,
  and main() with a file argument and --version, as in the course template.
- test_tool.py uses unittest, with one bad input and one clean input.
- sample.txt has made-up data only. Fake secrets start with FAKE_.
- README.md covers: what it checks, link to the Redis December 2026 incident,
  how to run, sample output and limitations.

How to help me:
1. First explain the idea and ask me what checks I want.
2. Give the code in small steps and explain each part in simple words.
3. After each step, tell me how to test it and suggest a commit message.
4. Guide me through branch student/ID, commits, push, pull request and
   tag r-ID-v1.0.0. Explain each Git command so that I run it myself.
5. At the end, ask me three questions to check that I understand my code.
```

Example of the filled lines for tool 08:

```text
My roll ID: demo01
My tool: 08, Redis config auditor
Input: a redis.conf file
It must report: protected-mode off, open bind, no password
```

Use AI to learn, not only to copy. Run and test everything yourself, be ready to explain any line, and write in your README how you used AI. The answers to the four questions in section 6 must be your own.
