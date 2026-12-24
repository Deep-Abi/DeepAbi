<#
    Remove-DeepAbi-UnusedAssets.ps1

    Deletes the 24 Group A image files and css/pages/service.css that were
    confirmed unreferenced by an audit of every HTML page, stylesheet, script,
    Python builder, site.webmanifest and sitemap.xml in the project.

    Nothing is destroyed outright: every file is copied into a timestamped
    backup folder NEXT TO the project (not inside it, so it can never be picked
    up by a build or an upload), the copy is verified by comparing SHA-256
    hashes of the original and the backup, and only then is the original
    removed. A hash mismatch aborts that file, discards the bad backup and
    leaves the original untouched. Delete the backup folder yourself once you
    are satisfied.

    NOT touched by this script, by design:
      * Group B brand masters - logos_icons/**, logos/DeepAbi.*,
        home/DeepAbi_logo.*, home/DeepAbi_icon.*  (unused by the site, but they
        are source artwork, not stale renders)
      * assets/images/services/*/services-hero-illustration.*  (held behind
        SHOW_SERVICES_HERO_ILLUSTRATION = False with a documented reason)
      * service-consulting-design-qa.html  (orphaned, but still to be reviewed)

    Usage:
      powershell -ExecutionPolicy Bypass -File .\Remove-DeepAbi-UnusedAssets.ps1
      powershell -ExecutionPolicy Bypass -File .\Remove-DeepAbi-UnusedAssets.ps1 -WhatIf
#>

[CmdletBinding()]
param(
    [string] $ProjectRoot = 'I:\My Drive\work-station\DeepAbi-Innovations\DeepAbi',
    [switch] $WhatIf
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

# --- relative paths, exactly as audited -------------------------------------
$targets = @(
    # About hero art superseded by deepabi-about-illustration
    'assets\images\about\avif\deepabi-about-hero.avif'
    'assets\images\about\webp\deepabi-about-hero.webp'
    'assets\images\about\png\deepabi-about-hero.png'
    # Globe replaced by deepabi-hero-transparent in the home hero
    'assets\images\home\avif\deepabi-globe.avif'
    'assets\images\home\webp\deepabi-globe.webp'
    'assets\images\home\png\deepabi-globe.png'
    # Success Stories card uses deepabi-project-monitor instead
    'assets\images\projects\avif\deepabi-project-case-study.avif'
    'assets\images\projects\webp\deepabi-project-case-study.webp'
    'assets\images\projects\png\deepabi-project-case-study.png'
    # Never referenced
    'assets\images\services\avif\web_applications.avif'
    'assets\images\services\webp\web_applications.webp'
    'assets\images\services\jpg\DeepAbi_Web_Applications_Under150KB.jpg'
    # Placeholder avatars for testimonials that do not exist
    'assets\images\testimonials\jpg\client-avatar-1.jpg'
    'assets\images\testimonials\webp\client-avatar-1.webp'
    'assets\images\testimonials\png\client-avatar-1.png'
    'assets\images\testimonials\jpg\client-avatar-2.jpg'
    'assets\images\testimonials\webp\client-avatar-2.webp'
    'assets\images\testimonials\png\client-avatar-2.png'
    'assets\images\testimonials\jpg\client-avatar-3.jpg'
    'assets\images\testimonials\webp\client-avatar-3.webp'
    'assets\images\testimonials\png\client-avatar-3.png'
    'assets\images\testimonials\jpg\client-avatar-4.jpg'
    'assets\images\testimonials\webp\client-avatar-4.webp'
    'assets\images\testimonials\png\client-avatar-4.png'
    # Stylesheet loaded by no page; no builder emits a single .svc-* class
    'css\pages\service.css'
)

Write-Host "DeepAbi unused-asset cleanup" -ForegroundColor Cyan
Write-Host ("Project root : {0}" -f $ProjectRoot)

if (-not (Test-Path -LiteralPath $ProjectRoot -PathType Container)) {
    throw "Project root not found: $ProjectRoot"
}

# A project root that does not contain index.html is almost certainly the wrong
# folder; stop rather than deleting from somewhere unexpected.
if (-not (Test-Path -LiteralPath (Join-Path $ProjectRoot 'index.html'))) {
    throw "No index.html under '$ProjectRoot' - refusing to run against this folder."
}

$stamp     = Get-Date -Format 'yyyyMMdd-HHmmss'
$backupDir = Join-Path (Split-Path -Parent $ProjectRoot) ("DeepAbi-removed-assets-$stamp")
Write-Host ("Backup folder: {0}" -f $backupDir)
Write-Host ''

$found = @(); $absent = @()
foreach ($rel in $targets) {
    $full = Join-Path $ProjectRoot $rel
    if (Test-Path -LiteralPath $full -PathType Leaf) { $found += $rel } else { $absent += $rel }
}

Write-Host ("Listed {0} file(s): {1} present, {2} already gone." -f $targets.Count, $found.Count, $absent.Count)
foreach ($rel in $absent) { Write-Host ("  already absent : {0}" -f $rel) -ForegroundColor DarkGray }
Write-Host ''

if ($found.Count -eq 0) { Write-Host 'Nothing to do.' -ForegroundColor Green; return }

if ($WhatIf) {
    Write-Host 'WhatIf - no file will be touched.' -ForegroundColor Yellow
    Write-Host 'Each of these would be copied to the backup folder, verified by'
    Write-Host 'SHA-256 against the original, and only then removed:'
    Write-Host ''
    $total = 0
    foreach ($rel in $found) {
        $item   = Get-Item -LiteralPath (Join-Path $ProjectRoot $rel)
        $total += $item.Length
        $hash   = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash
        Write-Host ("  {0,10:N0}  {1}  {2}" -f $item.Length, $hash.Substring(0,16).ToLower(), $rel)
    }
    Write-Host ''
    Write-Host ("  {0} file(s), {1:N0} bytes ({2:N2} MB) would be freed." -f $found.Count, $total, ($total/1MB))
    Write-Host 'Re-run without -WhatIf to apply.' -ForegroundColor Yellow
    return
}

New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
if (-not (Test-Path -LiteralPath $backupDir -PathType Container)) {
    throw "Could not create backup folder: $backupDir"
}

$removed = 0; $failed = @()
foreach ($rel in $found) {
    $src = Join-Path $ProjectRoot $rel
    $dst = Join-Path $backupDir  $rel
    try {
        $dstParent = Split-Path -Parent $dst
        if (-not (Test-Path -LiteralPath $dstParent)) {
            New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
        }

        $srcLen  = (Get-Item -LiteralPath $src).Length
        $srcHash = (Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash

        Copy-Item -LiteralPath $src -Destination $dst -Force

        # The original is removed only once the backup is proven identical by
        # content, not just by size. A truncated or partially-flushed copy over
        # a network/Drive-synced path has the wrong hash and aborts this file.
        if (-not (Test-Path -LiteralPath $dst -PathType Leaf)) {
            throw 'backup copy missing after Copy-Item'
        }
        $dstHash = (Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash
        if ($dstHash -ne $srcHash) {
            # Do not leave a corrupt backup sitting there looking authoritative.
            Remove-Item -LiteralPath $dst -Force -ErrorAction SilentlyContinue
            throw ("SHA-256 mismatch - original kept (source {0}, backup {1})" -f `
                   $srcHash.Substring(0,16).ToLower(), $dstHash.Substring(0,16).ToLower())
        }

        Remove-Item -LiteralPath $src -Force
        if (Test-Path -LiteralPath $src) { throw 'file still present after Remove-Item' }

        $removed++
        Write-Host ("  removed : {0}  ({1:N0} bytes, sha256 {2} verified)" -f `
                    $rel, $srcLen, $srcHash.Substring(0,16).ToLower()) -ForegroundColor Green
    }
    catch {
        $failed += [pscustomobject]@{ Path = $rel; Reason = $_.Exception.Message }
        Write-Host ("  FAILED  : {0}  -  {1}" -f $rel, $_.Exception.Message) -ForegroundColor Red
    }
}

Write-Host ''
Write-Host ("Removed {0} of {1} file(s)." -f $removed, $found.Count) -ForegroundColor Cyan
Write-Host ("Backups kept in: {0}" -f $backupDir)

if ($failed.Count -gt 0) {
    Write-Host ''
    Write-Host 'Some files could not be removed:' -ForegroundColor Red
    $failed | Format-Table -AutoSize
    exit 1
}

Write-Host ''
Write-Host 'Done. Nothing needs rebuilding - none of these files was referenced.' -ForegroundColor Green
