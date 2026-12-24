<#
  Remove-DeepAbi-UnusedAssets.ps1   (rev 2 - 23 Dec 2026)

  DRY RUN BY DEFAULT. Nothing is deleted unless you pass -Execute.

  IMPORTANT - this script does NOT use its own folder as the project root.
  You may keep it anywhere (e.g. C:\Users\deepa\Downloads\deepabi\res1).
  It always operates on -ProjectRoot, which defaults to the live project:
      I:\My Drive\work-station\DeepAbi-Innovations\DeepAbi
  Before touching anything it verifies that root really is the DeepAbi site,
  and aborts with a non-zero exit code if it is not.

  Evidence behind the delete list (re-verified 23 Dec 2026):
   1. Static sweep - a file is listed only if its full relative path, its
      filename AND its bare name appear nowhere in: the 20 .html pages,
      css/common.css + 9 css/pages/*.css, js/common.js + 5 js/pages/*.js,
      sitemap.xml, site.webmanifest, robots.txt, and scripts/build_site.py
      + scripts/pages/build_*.py (these compose <picture> paths dynamically
      as folder/<fmt>/<name>.<ext>, so the bare-name test is what finds them).
   2. Rendered check - all 18 content pages were loaded in a real browser with
      lazy-loading forced, collecting every img.currentSrc, every <source>
      srcset candidate and every CSS background-image: 882 distinct asset
      paths. ZERO files in the list below were among them, and there were
      ZERO requested paths missing from disk.
   3. Mentions in .md docs or an earlier cleanup .ps1 were NOT counted as
      usage - a changelog entry does not make an image part of the site.

  Removes: 138 image files + 2 dead code files
  Protects: 22 brand masters / logos / READMEs / source art

  Usage:
    .\Remove-DeepAbi-UnusedAssets.ps1                 # dry run, default root
    .\Remove-DeepAbi-UnusedAssets.ps1 -Execute        # delete, default root
    .\Remove-DeepAbi-UnusedAssets.ps1 -ProjectRoot 'D:\path\to\DeepAbi'
#>
[CmdletBinding()]
param(
  [string]$ProjectRoot = 'I:\My Drive\work-station\DeepAbi-Innovations\DeepAbi',
  [switch]$Execute
)

$ErrorActionPreference = 'Stop'

# ---------------------------------------------------------------
# 1. Resolve and validate the project root. Abort if it is wrong.
# ---------------------------------------------------------------
if (-not (Test-Path -LiteralPath $ProjectRoot)) {
  Write-Error "Project root does not exist: $ProjectRoot"; exit 2
}
$ProjectRoot = (Resolve-Path -LiteralPath $ProjectRoot).Path

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
if ($ScriptDir -and ($ScriptDir.TrimEnd('\') -ieq $ProjectRoot.TrimEnd('\'))) {
  Write-Host "Note: script is running from inside the project root." -ForegroundColor DarkGray
} else {
  Write-Host "Script location : $ScriptDir" -ForegroundColor DarkGray
}
Write-Host "Project root    : $ProjectRoot" -ForegroundColor Cyan

# Fingerprint: these must all exist for this to be the DeepAbi site.
$Fingerprint = @(
  'index.html','services.html','contact.html',
  'css\common.css','css\pages\services.css',
  'js\common.js',
  'scripts\build_site.py','scripts\pages\build_service_pages.py',
  'assets\images'
)
$missing = @()
foreach ($f in $Fingerprint) {
  if (-not (Test-Path -LiteralPath (Join-Path $ProjectRoot $f))) { $missing += $f }
}
if ($missing.Count -gt 0) {
  Write-Host ''
  Write-Error ("ABORTING - '$ProjectRoot' does not look like the DeepAbi project.`n" +
               "Missing: " + ($missing -join ', ') + "`n" +
               "Pass the correct folder with -ProjectRoot.")
  exit 3
}
Write-Host ('Root verified - all {0} expected DeepAbi files present.' -f $Fingerprint.Count) -ForegroundColor Green

# A second guard: the assets tree must be substantial, so we never run
# against a half-synced or empty copy and 'delete' things that merely are
# not there yet.
$assetCount = (Get-ChildItem -LiteralPath (Join-Path $ProjectRoot 'assets\images') -Recurse -File -ErrorAction SilentlyContinue).Count
if ($assetCount -lt 800) {
  Write-Error "ABORTING - only $assetCount files under assets\images (expected ~1447). This copy looks incomplete."
  exit 4
}
Write-Host "Asset tree      : $assetCount files found." -ForegroundColor Green
Write-Host ''

# ---------------------------------------------------------------
# 2. Protected files - never removed, even if listed by mistake.
# ---------------------------------------------------------------
$Protected = @(
  'assets/images/home/jpg/DeepAbi_logo.jpg',
  'assets/images/home/png/DeepAbi_icon.png',
  'assets/images/home/svg/DeepAbi_icon.svg',
  'assets/images/home/svg/DeepAbi_logo.svg',
  'assets/images/home/webp/DeepAbi_icon.webp',
  'assets/images/home/webp/DeepAbi_logo.webp',
  'assets/images/icons/README.md',
  'assets/images/illustrations/README.md',
  'assets/images/logos_icons/icon/with_background/avif/icon-wb.avif',
  'assets/images/logos_icons/icon/with_background/jpg/icon-wb.jpg',
  'assets/images/logos_icons/icon/with_background/webp/icon-wb.webp',
  'assets/images/logos_icons/icon/without_background/avif/icon_wob.avif',
  'assets/images/logos_icons/icon/without_background/png/icon_wob.png',
  'assets/images/logos_icons/icon/without_background/webp/icon_wob.webp',
  'assets/images/logos_icons/logo/with_background/avif/logo_wb.avif',
  'assets/images/logos_icons/logo/with_background/jpg/logo_wb.jpg',
  'assets/images/logos_icons/logo/with_background/webp/logo_wb.webp',
  'assets/images/logos_icons/logo/without_background/avif/logo_wob.avif',
  'assets/images/logos_icons/logo/without_background/png/logo_wob.png',
  'assets/images/logos_icons/logo/without_background/webp/logo_wob.webp',
  'assets/images/services/avif/deepabi_services_art_transparent.avif',
  'assets/images/services/cloud_and_maintenance/README.txt',
  $null) | Where-Object { $_ }

# ---------------------------------------------------------------
# 3. Deletion targets.
# ---------------------------------------------------------------
$Targets = @(
  'assets/images/about/avif/deepabi-about-hero.avif',
  'assets/images/about/png/deepabi-about-hero.png',
  'assets/images/about/webp/deepabi-about-hero.webp',
  'assets/images/projects/avif/deepabi-project-case-study.avif',
  'assets/images/projects/png/deepabi-project-case-study.png',
  'assets/images/projects/webp/deepabi-project-case-study.webp',
  'assets/images/services/ai_and_automation/avif/icons/audit_timeline_icon.avif',
  'assets/images/services/ai_and_automation/avif/icons/audit_trail_saved.avif',
  'assets/images/services/ai_and_automation/avif/icons/auto_action_icon.avif',
  'assets/images/services/ai_and_automation/avif/icons/incoming_document_icon.avif',
  'assets/images/services/ai_and_automation/avif/icons/incoming_email_icon.avif',
  'assets/images/services/ai_and_automation/avif/icons/incoming_form_icon.avif',
  'assets/images/services/ai_and_automation/avif/icons/notification_sent.avif',
  'assets/images/services/ai_and_automation/avif/icons/notifications_icon.avif',
  'assets/images/services/ai_and_automation/avif/icons/orchestration_board_icon.avif',
  'assets/images/services/ai_and_automation/avif/icons/owner_assigned.avif',
  'assets/images/services/ai_and_automation/avif/icons/status_visible.avif',
  'assets/images/services/ai_and_automation/avif/illustrations/automation_problem_engine.avif',
  'assets/images/services/ai_and_automation/png/icons/audit_timeline_icon.png',
  'assets/images/services/ai_and_automation/png/icons/audit_trail_saved.png',
  'assets/images/services/ai_and_automation/png/icons/auto_action_icon.png',
  'assets/images/services/ai_and_automation/png/icons/incoming_document_icon.png',
  'assets/images/services/ai_and_automation/png/icons/incoming_email_icon.png',
  'assets/images/services/ai_and_automation/png/icons/incoming_form_icon.png',
  'assets/images/services/ai_and_automation/png/icons/notification_sent.png',
  'assets/images/services/ai_and_automation/png/icons/notifications_icon.png',
  'assets/images/services/ai_and_automation/png/icons/orchestration_board_icon.png',
  'assets/images/services/ai_and_automation/png/icons/owner_assigned.png',
  'assets/images/services/ai_and_automation/png/icons/status_visible.png',
  'assets/images/services/ai_and_automation/png/illustrations/automation_problem_engine.png',
  'assets/images/services/ai_and_automation/webp/icons/audit_timeline_icon.webp',
  'assets/images/services/ai_and_automation/webp/icons/audit_trail_saved.webp',
  'assets/images/services/ai_and_automation/webp/icons/auto_action_icon.webp',
  'assets/images/services/ai_and_automation/webp/icons/incoming_document_icon.webp',
  'assets/images/services/ai_and_automation/webp/icons/incoming_email_icon.webp',
  'assets/images/services/ai_and_automation/webp/icons/incoming_form_icon.webp',
  'assets/images/services/ai_and_automation/webp/icons/notification_sent.webp',
  'assets/images/services/ai_and_automation/webp/icons/notifications_icon.webp',
  'assets/images/services/ai_and_automation/webp/icons/orchestration_board_icon.webp',
  'assets/images/services/ai_and_automation/webp/icons/owner_assigned.webp',
  'assets/images/services/ai_and_automation/webp/icons/status_visible.webp',
  'assets/images/services/ai_and_automation/webp/illustrations/automation_problem_engine.webp',
  'assets/images/services/avif/application-development.avif',
  'assets/images/services/avif/cloud-maintenance.avif',
  'assets/images/services/avif/custom-business-software.avif',
  'assets/images/services/avif/custom_business_software_process.avif',
  'assets/images/services/avif/integration-modernisation.avif',
  'assets/images/services/avif/saas-product-development.avif',
  'assets/images/services/avif/web_applications.avif',
  'assets/images/services/avif/website-development-workspace.avif',
  'assets/images/services/custom_business_software/avif/custom_business_software_process.avif',
  'assets/images/services/custom_business_software/avif/custom_crm_flow_assigned_lead.avif',
  'assets/images/services/custom_business_software/avif/custom_crm_flow_new_enquiry.avif',
  'assets/images/services/custom_business_software/avif/custom_crm_flow_scheduled_follow_up.avif',
  'assets/images/services/custom_business_software/avif/custom_crm_flow_visible_deal.avif',
  'assets/images/services/custom_business_software/jpg/custom_business_software_process.jpg',
  'assets/images/services/custom_business_software/png/custom_crm_flow_assigned_lead.png',
  'assets/images/services/custom_business_software/png/custom_crm_flow_new_enquiry.png',
  'assets/images/services/custom_business_software/png/custom_crm_flow_scheduled_follow_up.png',
  'assets/images/services/custom_business_software/png/custom_crm_flow_visible_deal.png',
  'assets/images/services/custom_business_software/webp/custom_business_software_process.webp',
  'assets/images/services/custom_business_software/webp/custom_crm_flow_assigned_lead.webp',
  'assets/images/services/custom_business_software/webp/custom_crm_flow_new_enquiry.webp',
  'assets/images/services/custom_business_software/webp/custom_crm_flow_scheduled_follow_up.webp',
  'assets/images/services/custom_business_software/webp/custom_crm_flow_visible_deal.webp',
  'assets/images/services/custom_business_software_concepts/avif/custom_crm_flow_assigned_lead.avif',
  'assets/images/services/custom_business_software_concepts/avif/custom_crm_flow_new_enquiry.avif',
  'assets/images/services/custom_business_software_concepts/avif/custom_crm_flow_scheduled_follow_up.avif',
  'assets/images/services/custom_business_software_concepts/avif/custom_crm_flow_visible_deal.avif',
  'assets/images/services/custom_business_software_concepts/png/custom_crm_flow_assigned_lead.png',
  'assets/images/services/custom_business_software_concepts/png/custom_crm_flow_new_enquiry.png',
  'assets/images/services/custom_business_software_concepts/png/custom_crm_flow_scheduled_follow_up.png',
  'assets/images/services/custom_business_software_concepts/png/custom_crm_flow_visible_deal.png',
  'assets/images/services/custom_business_software_concepts/webp/custom_crm_flow_assigned_lead.webp',
  'assets/images/services/custom_business_software_concepts/webp/custom_crm_flow_new_enquiry.webp',
  'assets/images/services/custom_business_software_concepts/webp/custom_crm_flow_scheduled_follow_up.webp',
  'assets/images/services/custom_business_software_concepts/webp/custom_crm_flow_visible_deal.webp',
  'assets/images/services/integration_and_modernisation/avif/icons/customer_data_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/exception_review_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/field_mapping_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/format_conversion_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/map_fields_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/reconcile_totals_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/secure_api_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/store_accounting_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/sync_history_icon.avif',
  'assets/images/services/integration_and_modernisation/avif/icons/validate_records_icon.avif',
  'assets/images/services/integration_and_modernisation/png/icons/customer_data_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/exception_review_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/field_mapping_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/format_conversion_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/map_fields_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/reconcile_totals_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/secure_api_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/store_accounting_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/sync_history_icon.png',
  'assets/images/services/integration_and_modernisation/png/icons/validate_records_icon.png',
  'assets/images/services/integration_and_modernisation/webp/icons/customer_data_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/exception_review_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/field_mapping_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/format_conversion_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/map_fields_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/reconcile_totals_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/secure_api_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/store_accounting_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/sync_history_icon.webp',
  'assets/images/services/integration_and_modernisation/webp/icons/validate_records_icon.webp',
  'assets/images/services/jpg/DeepAbi_Web_Applications_Under150KB.jpg',
  'assets/images/services/jpg/application-development.jpg',
  'assets/images/services/jpg/cloud-maintenance.jpg',
  'assets/images/services/jpg/custom-business-software.jpg',
  'assets/images/services/jpg/custom_business_software_process.jpg',
  'assets/images/services/jpg/integration-modernisation.jpg',
  'assets/images/services/jpg/saas-product-development.jpg',
  'assets/images/services/jpg/website-development-workspace.jpg',
  'assets/images/services/png/website-development-workspace.png',
  'assets/images/services/webp/application-development.webp',
  'assets/images/services/webp/cloud-maintenance.webp',
  'assets/images/services/webp/custom-business-software.webp',
  'assets/images/services/webp/custom_business-software.webp',
  'assets/images/services/webp/custom_business_software_process.webp',
  'assets/images/services/webp/integration-modernisation.webp',
  'assets/images/services/webp/saas-product-development.webp',
  'assets/images/services/webp/web_applications.webp',
  'assets/images/services/webp/website-development-workspace.webp',
  'assets/images/services/webp/website_development_workspace.webp',
  'assets/images/testimonials/jpg/client-avatar-1.jpg',
  'assets/images/testimonials/jpg/client-avatar-2.jpg',
  'assets/images/testimonials/jpg/client-avatar-3.jpg',
  'assets/images/testimonials/jpg/client-avatar-4.jpg',
  'assets/images/testimonials/png/client-avatar-1.png',
  'assets/images/testimonials/png/client-avatar-2.png',
  'assets/images/testimonials/png/client-avatar-3.png',
  'assets/images/testimonials/png/client-avatar-4.png',
  'assets/images/testimonials/webp/client-avatar-1.webp',
  'assets/images/testimonials/webp/client-avatar-2.webp',
  'assets/images/testimonials/webp/client-avatar-3.webp',
  'assets/images/testimonials/webp/client-avatar-4.webp',
  # --- dead code (no page loads these; no selector of theirs is used) ---
  'css/pages/service.css',
  'js/pages/services.js',
  $null) | Where-Object { $_ }

$Log = Join-Path $ProjectRoot ('asset-cleanup-{0:yyyyMMdd-HHmmss}.log' -f (Get-Date))
$hit=0; $absent=0; $guard=0; $bytes=0
foreach ($rel in $Targets) {
  if ($Protected -contains $rel) { Write-Host "PROTECTED, skipped: $rel" -ForegroundColor Yellow; $guard++; continue }
  $full = Join-Path $ProjectRoot ($rel -replace '/','\')
  if (-not (Test-Path -LiteralPath $full)) { $absent++; continue }
  $sz = (Get-Item -LiteralPath $full).Length
  $hit++; $bytes += $sz
  if ($Execute) {
    Remove-Item -LiteralPath $full -Force
    Add-Content -Path $Log -Value "deleted`t$rel`t$sz"
    Write-Host "deleted      : $rel" -ForegroundColor Green
  } else {
    Write-Host "would delete : $rel ($sz bytes)" -ForegroundColor Cyan
  }
}

$mb = [math]::Round($bytes/1MB,2)
Write-Host ''
if ($Execute) {
  Write-Host "DONE. Deleted $hit files, $mb MB. Protected $guard. Already absent $absent." -ForegroundColor Green
  Write-Host "Log: $Log" -ForegroundColor Green
  Write-Host 'Now re-run the site build and reload the pages to confirm nothing broke.' -ForegroundColor Yellow
} else {
  Write-Host "DRY RUN - nothing was deleted." -ForegroundColor Cyan
  Write-Host "Would delete $hit files, $mb MB. Protected $guard. Already absent $absent." -ForegroundColor Cyan
  Write-Host 'Re-run with -Execute to apply.' -ForegroundColor Cyan
}
