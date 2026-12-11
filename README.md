# Before the Exploit: How Attackers Target IIS Servers with NemesIIS (CVE-2026-142748), and How to Prepare Cortex XDR

> Industry overview based on public vendor research and general defensive best practice. Not an official advisory.

## Why this vulnerability matters to the whole industry

**NemesIIS (CVE-2026-142748)** is a critical (**CVSS 9.8**) pre-authentication remote code execution flaw in classic ASP.NET on Microsoft IIS. It affects .NET Framework 3.5 and 4.6.2–4.8.1 on supported Windows 10, Windows 11 and Windows Server 2016–2025.

Because the flaw sits in the **built-in IIS and ASP.NET request pipeline**, not in a specific application, default servers with IIS and classic ASP.NET are exposed out of the box. That includes common platforms such as Exchange, SharePoint and RD Web Access portals.

Microsoft released a patch on **Dec. 8, 2026**. Unit 42 reports in-the-wild exploitation within hours of disclosure, public proof-of-concept code, and a sharp rise in activity once a **mass scanner** began using a modified PoC. Unit 42 also observed more than a million internet-exposed ASP.NET instances on affected .NET versions in the week before the patch.

For defenders, that means the time between disclosure and attack is measured in **hours, not weeks**.

---

## How attacks typically unfold before exploitation

Large-scale exploitation of web server flaws follows a well-known pattern across the industry.

### 1. Discovery
Automated scanners sweep large IP ranges looking for IIS servers running ASP.NET. Traffic usually comes from cloud and VPS providers and starts soon after a PoC is published.

### 2. Fingerprinting
Scanners read response headers and error pages to confirm the technology stack. Headers such as these make the job easy:

```
Server: Microsoft-IIS/10.0
X-Powered-By: ASP.NET
X-AspNet-Version: 4.0.30319
```

### 3. Exploit attempts
NemesIIS chains three quirks in one crafted GET request (per Unit 42):
1. An **overlong URL (over 259 characters)** with `/.../` segments pushes ASP.NET's path check into a weak fallback, allowing traversal to built-in `.aspx` files under `C:\Windows\WinSxS`
2. A **cookieless session token** `/(X(...))/` plus a `..?` sequence desynchronizes how IIS and ASP.NET split the path and query string
3. **Smuggled characters** inject VB.NET code that ASP.NET compiles (`vbc.exe`) and runs inside `w3wp.exe`

Because the target files under WinSxS vary by .NET version, automated tools commonly **try several paths** until one works.

**Indicators defenders can look for:**
- Very long URLs containing `/.../`, `/(X(...))/` or `WinSxS`
- Encoded quotation marks or line separators in request paths
- Clusters of failed requests followed by a success
- ⚠️ Unit 42 notes that **exploitation can succeed even when IIS logs an HTTP 500**

### 4. Post-exploitation (publicly reported)
Unit 42 reports activity including:
- Reconnaissance commands and **internal subnet sweeps**
- Searches for the **ASP.NET machineKey**, which can allow forged ViewState and persistent access
- **Second-stage payloads** delivered with PowerShell or certutil, and chunked Base64 delivery when downloads are blocked
- Commands passed through `WScript.Shell`, `System.Diagnostics.Process.Start` or custom HTTP headers

---

## What organizations should configure before an attack

### 1. Cortex XDR: endpoint protection on web servers
The XDR agent sees the attack once code executes inside `w3wp.exe`. Recommended baseline:

- **Coverage:** every internet-facing IIS server has an agent, assigned to a **dedicated web-server Prevention policy** placed above the default
- **Malware profile:**
  - **ASP & ASPX Files → Block** *(default: Disabled)*
  - **On-write File Examination → ASP & ASPX files → Enabled** *(default: Disabled)*
  - Leave *unknown to WildFire* on **Run Local Analysis** to avoid quarantining legitimate pages after deployments
  - Quarantine for executables, DLLs and scripts → **Enabled**
  - Anti Webshell Protection, IIS Protection, Behavioral Threat Protection, Malicious Child Process Protection → **Block**
- **Exclusions:** avoid exclusions on `C:\inetpub`, `Temporary ASP.NET Files` or `w3wp.exe`
- **Versions:** keep agent and content current. Newer protection modules depend on them
- **Custom BIOC:** alert (and prevent, where licensed) on `w3wp.exe` spawning `vbc.exe`, `cmd.exe` or `powershell.exe`

### 2. Cortex XDR: visibility before code runs
Discovery, fingerprinting and exploit attempts are **network-level** activity. To see them:

- **Ingest IIS logs** (for example, with the XDR Collector) and alert on clusters of requests containing `WinSxS` or `/.../`
- **Ingest NGFW logs** so firewall threat detections correlate with endpoint alerts
- Use Unit 42's published **XQL hunting query** for NemesIIS
- Add known malicious IPs and hashes from threat intelligence as **IOCs**
- **Cortex Xpanse** (if licensed): enable the *Microsoft IIS Web Server Attack Surface Rule* to find exposed servers

### 3. Network: stop attempts at the edge
- Enable the **Threat Prevention signature** for this CVE (listed in the Unit 42 brief) with action **reset-both**
- Enable **SSL inbound inspection** for HTTPS applications
- Use IP threat intelligence to block known malicious sources
- Restrict source IPs or regions where an application serves a known audience

### 4. IIS hardening
- Remove `X-Powered-By`, disable the version header (`enableVersionHeader="false"`) and remove the `Server` header
- Use custom error pages
- Temporary mitigation only: Request Filtering to deny `(X(`, `(S(`, `...`, `WinSxS` and a lower `maxUrl`. Test applications first, since attackers adapt encodings
- Disable cookieless sessions where not required (`cookieless="UseCookies"`)
- Add **`sc-bytes`** and **`cs-bytes`** to IIS logging to support later investigation

### 5. Remediation
- Apply Microsoft's **Dec. 8, 2026 .NET Framework security updates** and reboot
- **Rotate ASP.NET machineKeys** (synchronized across server farms) and restart IIS, as Unit 42 recommends
- Treat WAF rules and path-handling changes as **temporary cover**, not a fix

---

## Key takeaway

NemesIIS follows a pattern the industry has seen many times: public disclosure, rapid mass scanning, automated exploitation, then attempts at persistence and credential theft. **Firewall controls and log ingestion give early warning. A well-tuned Cortex XDR policy limits what attackers can do after exploitation. Patching and key rotation close the door.**

---

### References
- Unit 42 threat brief: https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/
- Microsoft Security Update Guide: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748

*XDR menu names may vary slightly between console versions.*
