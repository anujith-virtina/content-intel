# SEO research agent run for all 5 sites (virtina, chatsku, eldercarematters, eldercareguild, tribelistings).
# Started DAILY at 7:00 AM by Windows Task Scheduler (task name: ContentIntelSEO). Runbook: .claude/commands/seo-run.md.
# Needs: computer on and signed in, Chrome open and signed in to onsite.so and Google Docs, with the Claude in Chrome extension.
# Logs go to logs\seo-YYYY-MM-DD.log. Use -Test to check Chrome and onsite access only (changes nothing).
param([switch]$Test)

$root = 'C:\content-intel'
Set-Location $root
New-Item -ItemType Directory -Force -Path "$root\logs" | Out-Null
$log = "$root\logs\seo-$(Get-Date -Format 'yyyy-MM-dd')$(if ($Test) {'-test'}).log"

if ($Test) {
  $prompt = 'TEST ONLY. Change nothing. Open a new Chrome tab, load https://onsite.so/sites and report whether it is signed in and lists virtina.com, chatsku.com, eldercarematters.com, eldercareguild.com and tribelistings.com. Then load the report Google Doc from seo/config.json and report whether it opens for editing. Close the tab and stop.'
} else {
  $prompt = @'
Scheduled SEO research agent run (set up by the user on 2026-11-27: runs daily). Follow .claude/commands/seo-run.md exactly, using seo/config.json. The user has authorised this run to collect data, write fix files, create WordPress DRAFTS (never publish or change live content), and replace the content of the report Google Doc. Never type passwords, never complete CAPTCHAs, never buy anything. Open a NEW Chrome tab for the run and close it at the end. Do not touch the user's other tabs. Finish with a short summary of what was collected, flagged, drafted and reported, or why a step was skipped.
'@
}

"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') start (Test=$Test) ===" | Out-File -FilePath $log -Append -Encoding utf8
& 'C:\Users\ASUS\.local\bin\claude.exe' --chrome -p $prompt --allowedTools 'Bash,PowerShell,Read,Write,Edit,Glob,Grep,Agent,Skill,WebFetch,WebSearch,mcp__claude-in-chrome' --max-turns 400 2>&1 | Out-File -FilePath $log -Append -Encoding utf8
"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') end ===" | Out-File -FilePath $log -Append -Encoding utf8
